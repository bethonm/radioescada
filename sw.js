/* sw.js - Offline do APP (casca), v3.2.2. Audios NAO sao precacheados em
 * massa: MP3 vai sempre pela rede, para nao encher o aparelho do ouvinte.
 *
 * Cache com prefixo proprio: o activate apaga SO caches deste prefixo
 * (versoes velhas desta radio). Nunca apaga cache de outro app no mesmo
 * dominio (ex.: moria-fm-*, ipueira-fm-*).
 * So resposta ok (2xx) entra no cache: 404/500 nunca envenena o offline.
 * Rede-primeiro (v3.0.7): erro HTTP online (404/500/...) tambem cai
 * para a ultima casca boa do cache, igual a falha de rede - publicacao
 * quebrada/apagada nao derruba quem ja tinha o app bom. Sem cache
 * bom, o erro HTTP volta honesto (nunca entra no cache).
 *
 * Casca em duas classes (v1.6):
 * - ESSENCIAIS (pagina, estilo, config, grade, motor, app): addAll
 *   atomico. Se um essencial faltar na publicacao, o install FALHA
 *   declarado no console e o service worker antigo continua valendo
 *   (nao serve casca quebrada pela metade).
 * - OPCIONAIS (programacao.js, manifest, logo, icones): um a um, melhor
 *   esforco. Faltar um opcional NAO derruba o offline inteiro: o resto
 *   da casca entra no cache e o console avisa qual arquivo ficou fora.
 *   O app ja tolera a falta (sem programacao = sem eventos; sem logo =
 *   mostra o nome). */
var PREFIXO_CACHE = "radio-github-automatica-";
var CACHE = PREFIXO_CACHE + "v32"; /* v3.2.2: motor/app novos nao servem velhos */
var CASCA_ESSENCIAL = [
  "./",
  "index.html",
  "style.css",
  "config.js",
  "grade.js",
  "motor.js",
  "app.js"
];
var CASCA_OPCIONAL = [
  "programacao.js",
  "manifest.webmanifest",
  "logo/logo.png",
  "icons/icon-192.png",
  "icons/icon-512.png"
];

self.addEventListener("install", function (e) {
  e.waitUntil(
    caches.open(CACHE).then(function (c) {
      return c.addAll(CASCA_ESSENCIAL).then(function () {
        /* Opcionais um a um: 404/falta de rede num deles so avisa. */
        return Promise.all(CASCA_OPCIONAL.map(function (url) {
          return c.add(url).catch(function () {
            console.warn("[radio v3.2.2] arquivo opcional fora do offline: " +
              url + " (o app funciona sem ele)");
          });
        }));
      }).catch(function (erro) {
        /* Essencial faltando: nao deixa cache novo vazio nem troca o
         * service worker que ja funciona; install rejeita declarado. */
        console.error("[radio v3.2.2] arquivo essencial da casca faltando " +
          "(" + CASCA_ESSENCIAL.join(", ") + "); offline nao atualizado.",
          erro);
        return caches.delete(CACHE).then(function () { throw erro; });
      });
    }).then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener("activate", function (e) {
  e.waitUntil(
    caches.keys().then(function (chaves) {
      return Promise.all(chaves.map(function (k) {
        var meu = k.indexOf(PREFIXO_CACHE) === 0;
        return (meu && k !== CACHE) ? caches.delete(k) : null;
      }));
    }).then(function () { return self.clients.claim(); })
  );
});

function guardarSeOk(requisicao, resposta) {
  if (!resposta || !resposta.ok) return; /* 404/500/opaque: nao cacheia */
  var copia = resposta.clone();
  caches.open(CACHE).then(function (c) { c.put(requisicao, copia); });
}

self.addEventListener("fetch", function (e) {
  var url = new URL(e.request.url);
  if (e.request.method !== "GET" || url.origin !== self.location.origin) return;

  /* Audio: rede, sem cache (nada de precache em massa). */
  if (/\.mp3$/i.test(url.pathname)) return;

  /* Grade/config/pagina: rede primeiro (atualizacao chega), cache de reserva. */
  var redePrimeiro = e.request.mode === "navigate" ||
    /\/(index\.html|config\.js|grade\.js|programacao\.js)?$/.test(url.pathname);
  if (redePrimeiro) {
    /* Reserva: ultima casca boa do cache. Vale para falha de rede E
     * para erro HTTP online (v3.0.7): 404/500 de publicacao quebrada
     * nao substitui o app bom de quem ja abriu. `erroHttp` = a
     * resposta de erro, devolvida honesta se nao houver cache bom
     * (script sem cache e sem rede continua JS vazio declarado). */
    function reserva(erroHttp) {
      return caches.match(e.request, { ignoreSearch: true })
        .then(function (r) {
          if (r) {
            if (erroHttp) {
              console.warn("[radio v3.2.2] rede devolveu " +
                erroHttp.status + " para " + url.pathname +
                "; servindo a ultima copia boa do cache");
            }
            return r;
          }
          if (e.request.mode === "navigate") {
            return caches.match("index.html").then(function (pagina) {
              return pagina || erroHttp || Response.error();
            });
          }
          if (erroHttp) return erroHttp;
          /* Script da casca fora do cache e sem rede (ex.: publicado
           * sem programacao.js): JS vazio declarado, nao o HTML da
           * pagina (que viraria erro de sintaxe no script). O app
           * tolera: sem programacao = sem eventos, sem config =
           * padroes, sem grade = aviso de grade vazia. */
          console.warn("[radio v3.2.2] sem rede e fora do cache: " +
            url.pathname);
          return new Response("/* radio v3.2.2: arquivo fora do offline */",
            { status: 200,
              headers: { "Content-Type": "application/javascript" } });
        });
    }
    e.respondWith(
      fetch(e.request).then(function (r) {
        if (r && r.ok) {
          guardarSeOk(e.request, r);
          return r;
        }
        return reserva(r || null);
      }).catch(function () { return reserva(null); })
    );
    return;
  }

  /* Demais arquivos da casca: cache primeiro, rede atualiza atras. */
  e.respondWith(
    caches.match(e.request, { ignoreSearch: true }).then(function (cacheado) {
      var rede = fetch(e.request).then(function (r) {
        guardarSeOk(e.request, r);
        return r;
      }).catch(function () { return cacheado; });
      return cacheado || rede;
    })
  );
});
