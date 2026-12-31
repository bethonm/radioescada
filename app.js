/* app.js - Tela da radio virtual (v3.2.2). v3.2.2: campo invalido nao converte em silencio
 * (fracao/texto/true, "false" em texto, abaixo do minimo
 * = invalido nomeado valendo nivel seguinte/padrao;
 * acima do teto corta no teto nomeando, igual ao motor);
 * rede nova do config aparece na ordem/caixa escritas
 * com URL segura; theme-color sincroniza com cores.fundo.
 * A grade vem de motor.js
 * (deterministica): abrir no meio da musica, pausar e voltar = volta
 * para o ponto da grade.
 *
 * Config editada na mao com tipo errado (comerciaisMinutos: 15 sem
 * colchetes, grade.slides = {}, redes.whatsapp = 123...) NAO mata o
 * app: cada campo invalido volta ao padrao com aviso no console
 * nomeando o campo, e o play funciona. Getter que lanca, funcao,
 * Date e ciclo idem (v3.0.8): campo ilegivel/invalido vale como
 * ausente, com aviso nomeando o campo (com teto anti-enxurrada). */
(function () {
  "use strict";
  var VERSAO_APP = "v3.2.2";
  /* Tetos anti-congelamento (v3.0.9), iguais no motor e no
   * Resumo da ferramenta: alem das primeiras 1.000 entradas de
   * blocos/insercoesAutomaticas o resto e ignorado com aviso
   * nomeando, em vez de travar o navegador. */
  var BLOCOS_MAX = 1000;
  var INSERCOES_MAX = 1000;
  /* Tetos agregados de eventos/passos/linha (v3.1.3; inativos
   * fora do teto na v3.1.5), iguais no motor e no app:
   * programacao plantada com 1.000 eventos de passos enormes
   * nao trava nem gera linha/texto gigante. Valem os
   * primeiros EVENTOS_MAX eventos ATIVOS POR DIA e
   * PASSOS_TOTAL_MAX passos ativos por dia
   * (PASSOS_MAX_POR_EVENTO por evento, tambem
   * no inativo retido); inativo/dia errado nao consome teto,
   * ativo depois de inativos continua valendo, e omitido
   * nomeado no aviso agregado e so ativo/passo ativo.
   * Linha normal nao muda. */
  var EVENTOS_MAX = 1000;
  var PASSOS_MAX_POR_EVENTO = 50;
  var PASSOS_TOTAL_MAX = 5000;
  var LINHA_MAX_ITENS = 20000;
  /* Tetos v3.2.0 UNIFICADOS app=motor (TETOS do motor,
   * declarados tambem no config.js): acima do teto corta
   * no teto com aviso nomeando; tipo errado volta ao
   * padrao/nivel seguinte, sem matar o app. */
  var TETOS = {
    minutosListaMax: 1000,
    quantidadeSinalHoraMax: 99,
    comerciaisPorIntervaloMax: 99,
    vinhetaACadaMax: 999,
    janelaSegundosMax: 86400,
    supressaoSinalHoraMinutosMax: 1440,
    espacamentoInsercaoVinhetaMax: 999,
    repeticaoMinimaMinutosMax: 10080,
    vinhetaPastaMaxCaracteres: 1000,
    repeticaoCandidatosMax: 200
  };
  function $(id) { return document.getElementById(id); }

  /* ---------- normalizacao defensiva config/grade/programacao ---------- */
  function objetoSimples(v) {
    return !!v && typeof v === "object" && !Array.isArray(v);
  }
  function avisarConfig(campo, esperado) {
    if (typeof console !== "undefined" && console.warn) {
      /* Texto limitado: nome de pasta/campo plantado gigante
       * nao vira aviso gigante (corte sem surrogate solto). */
      var texto = "[radio " + VERSAO_APP + "] " + campo +
        " invalido (esperado " + esperado + "); usando o padrao.";
      if (texto.length > 600) texto = cortarTexto(texto, 600) + "...";
      console.warn(texto);
    }
  }
  /* Aviso livre (sem "invalido/padrao"): para o que nao volta
   * ao padrao, ex.: enumeracao que lancou mas campo conhecido
   * valeu, arquivo com surrogate solto codificado. */
  function avisarTextoLivre(texto) {
    if (typeof console !== "undefined" && console.warn) {
      var completo = "[radio " + VERSAO_APP + "] " + texto;
      if (completo.length > 600) {
        completo = cortarTexto(completo, 600) + "...";
      }
      console.warn(completo);
    }
  }
  /* Agregador de avisos repetidos (duplicada/invalida de
   * regra/bloco): primeiros 20 verbatim nomeando o campo +
   * 1 resumo com total e omitidos, sem enxurrada. */
  var LIMITE_AVISOS_AGREGADOS = 20;
  function criarAgregadorAvisos(adiar) {
    /* adiar=true guarda as linhas para emitir depois do aviso
     * prioritario de saturacao (v3.1.3): saturacao nao some
     * atras do teto/enxurrada dos outros avisos de insercao. */
    return {
      total: 0, emitidos: 0, linhas: [],
      registrar: function (campo, esperado) {
        this.total += 1;
        if (this.emitidos < LIMITE_AVISOS_AGREGADOS) {
          this.emitidos += 1;
          if (adiar) this.linhas.push([campo, esperado]);
          else avisarConfig(campo, esperado);
        }
      },
      finalizar: function (campo, rotulo) {
        if (this.total > this.emitidos) {
          var esperado = rotulo + ": total de " + this.total +
            " aviso(s) (" + (this.total - this.emitidos) +
            " omitido(s) neste aviso; mostrados os primeiros " +
            this.emitidos + " exemplos acima)";
          if (adiar) this.linhas.push([campo, esperado]);
          else avisarConfig(campo, esperado);
        }
      },
      emitir: function () {
        this.linhas.forEach(function (linha) {
          avisarConfig(linha[0], linha[1]);
        });
        this.linhas = [];
      }
    };
  }
  /* ---------- leitura segura de dados simples (v3.0.8) ----------
   * Mesmo criterio do motor: so dado simples (objeto simples,
   * lista, texto/numero/true/false/null) entra; getter que lanca,
   * funcao, Date, classe e ciclo viram campo ausente/padrao com
   * aviso nomeando o campo. Sanitizacao ciente dos campos
   * conhecidos de cada documento, igual ao motor: campo
   * desconhecido e omitido sem ler o valor, herdado (mesmo
   * nao-enumeravel) nao entra, buraco de lista vira ausente,
   * orcamento por documento/campo e corte de lista/objeto
   * truncando nas primeiras entradas - tudo com aviso
   * agregado limitado (total + primeiros exemplos), sem
   * enxurrada nem texto quadratico no console. */
  var LIMITE_AVISOS_DADOS = 20;
  var avisosDados = 0;
  /* Mapa sem prototipo e com teto: campo "constructor"/
   * "__proto__" nao herda nem polui, e enxurrada de campos
   * nao vira memoria sem limite. */
  var camposDadosAvisados = Object.create(null);
  var totalCamposDadosAvisados = 0;
  var LIMITE_CAMPOS_DADOS_AVISADOS = 2000;
  function avisarDadoInvalido(campo, esperado) {
    if (!camposDadosAvisados[campo] &&
        totalCamposDadosAvisados < LIMITE_CAMPOS_DADOS_AVISADOS) {
      camposDadosAvisados[campo] = true;
      totalCamposDadosAvisados += 1;
    }
    if (avisosDados > LIMITE_AVISOS_DADOS) return;
    avisosDados += 1;
    if (avisosDados > LIMITE_AVISOS_DADOS) {
      avisarConfig("config/grade/programacao",
        "mais campos ilegiveis/invalidos omitidos alem dos " +
        LIMITE_AVISOS_DADOS + " avisos acima");
      return;
    }
    avisarConfig(campo, esperado);
  }
  var ESPERADO_LEGIVEL = "valor legivel (a leitura do campo lancou erro)";
  var ESPERADO_DADO_SIMPLES =
    "dado simples (texto, numero, true/false, lista ou objeto simples)";
  var DADO_INVALIDO = {};
  var PROFUNDIDADE_MAX_DADOS = 32;
  /* Orcamento de nos (objetos/listas) POR CAMPO de topo do
   * documento: lixo num campo nao consome o orcamento da grade
   * nem dos outros campos, e campo desconhecido nem e lido. */
  var NOS_MAX_POR_CAMPO = 250000;
  var ITENS_MAX_LISTA = 100000;
  var SANITIZAR_AVISA = true;
  var LIMITE_EXEMPLOS_AGREGADO = 5;
  var LIMITE_EXEMPLOS_CORTES = 10;

  /* Corte de texto sem deixar surrogate alto solto no fim
   * (ordem UTF-16 mantida, igual ao Resumo da ferramenta). */
  function cortarTexto(texto, maximo) {
    var t = String(texto);
    if (t.length <= maximo) return t;
    t = t.slice(0, maximo);
    var ultimo = t.charCodeAt(t.length - 1);
    if (ultimo >= 0xD800 && ultimo <= 0xDBFF) t = t.slice(0, -1);
    return t;
  }
  function exemploAgregado(texto) {
    var t = String(texto);
    return t.length > 80 ? cortarTexto(t, 80) + "..." : t;
  }

  /* ---------- especificacao de campos conhecidos ----------
   * Sanitizacao ciente do documento (config/grade/programacao):
   * so campo conhecido e lido (uma vez, so proprio); campo
   * desconhecido e omitido SEM ler o valor (lixo plantado nao
   * e percorrido nem retido para resanitizar depois) e o app
   * avisa agregado nomeando os primeiros exemplos. Blocos e
   * insercoes cortam em 1.000 ANTES de percorrer o resto;
   * lista/objeto acima do teto trunca nas primeiras entradas
   * com aviso agregado, nunca some inteiro. */
  var proximoIdSpec = 1;
  function specPrim() { return { tipo: "prim", id: proximoIdSpec++ }; }
  /* dias (bloco/evento): lista deduplicada/cortada para dias
   * unicos 0-6 ja no sanitizador (v3.1.1): 1.000 blocos com
   * dias repetido 10.000x nao viram copia nem indexOf
   * quadratico; aviso de corte agregado nomeando o campo. */
  function specDias() { return { tipo: "dias", id: proximoIdSpec++ }; }
  /* Minutos de marca (v3.2.2): lista sanitiza como lista;
   * nao-lista primitivo (15, "15", true, null) e
   * PRESERVADO como veio para validarConfig/app/Resumo
   * nomearem o campo invalido (vale nivel seguinte/
   * padrao no resolver) - omitir aqui calava o
   * diagnostico. Objeto nao-lista continua omitido. */
  function specMinutos(elemento) {
    return { tipo: "minutos", id: proximoIdSpec++,
             elemento: elemento, maximo: ITENS_MAX_LISTA };
  }
  function specLista(elemento, maximo) {
    return { tipo: "lista", id: proximoIdSpec++, elemento: elemento,
             maximo: maximo || ITENS_MAX_LISTA };
  }
  /* Lista de eventos: teto conta ATIVO, nao posicao (v3.1.5);
   * ver sanitizarEventos. */
  function specEventos(elemento) {
    return { tipo: "eventos", id: proximoIdSpec++, elemento: elemento };
  }
  function specMapa(elemento) {
    return { tipo: "mapa", id: proximoIdSpec++, elemento: elemento };
  }
  function specNuloOu(elemento) {
    return { tipo: "nuloOu", id: proximoIdSpec++, elemento: elemento };
  }
  function specObjeto(campos) {
    var mapa = Object.create(null), nomes = [];
    Object.keys(campos).forEach(function (nome) {
      mapa[nome] = campos[nome]; nomes.push(nome);
    });
    return { tipo: "objeto", id: proximoIdSpec++, campos: mapa,
             nomes: nomes };
  }
  var SPEC_PRIM = specPrim();
  var SPEC_LISTA_PRIM = specLista(SPEC_PRIM);
  var SPEC_MINUTOS = specMinutos(SPEC_PRIM);
  var SPEC_DIAS = specDias();
  var SPEC_ITEM = specObjeto({
    arquivo: SPEC_PRIM, titulo: SPEC_PRIM, duracao: SPEC_PRIM,
    pasta: SPEC_PRIM
  });
  var SPEC_LISTA_ITEM = specLista(SPEC_ITEM);
  var SPEC_MAPA_LISTA_ITEM = specMapa(SPEC_LISTA_ITEM);
  var SPEC_SLIDE = specObjeto({ arquivo: SPEC_PRIM, titulo: SPEC_PRIM });
  var SPEC_PASSO = specObjeto({
    tipo: SPEC_PRIM, pasta: SPEC_PRIM, arquivo: SPEC_PRIM,
    quantidade: SPEC_PRIM, ateProximoEvento: SPEC_PRIM
  });
  var SPEC_EVENTO = specObjeto({
    horario: SPEC_PRIM, nome: SPEC_PRIM, dias: SPEC_DIAS,
    ativo: SPEC_PRIM, inicioModo: SPEC_PRIM,
    janelaSegundos: SPEC_PRIM, _indice: SPEC_PRIM,
    passos: specLista(SPEC_PASSO, PASSOS_MAX_POR_EVENTO)
  });
  var SPEC_LISTA_EVENTO = specEventos(SPEC_EVENTO);
  var SPEC_PROGRAMACAO = specObjeto({ eventos: SPEC_LISTA_EVENTO });
  var SPEC_REGRA = specObjeto({
    pasta: SPEC_PRIM, aCadaMusicas: SPEC_PRIM, _indice: SPEC_PRIM
  });
  var SPEC_BLOCO = specObjeto({
    nome: SPEC_PRIM, inicio: SPEC_PRIM, fim: SPEC_PRIM,
    dias: SPEC_DIAS, pasta: SPEC_PRIM,
    vinhetaACada: SPEC_PRIM, comerciaisMinutos: SPEC_MINUTOS,
    comerciaisPorIntervalo: SPEC_PRIM,
    janelaComercialSegundos: SPEC_PRIM,
    horaCertaJanelaSegundos: SPEC_PRIM, comerciais: SPEC_PRIM,
    horaCerta: SPEC_PRIM, horaCertaModo: SPEC_PRIM,
    sinal: SPEC_PRIM, sinalMinutos: SPEC_MINUTOS,
    sinalQuantidade: SPEC_PRIM, sinalModo: SPEC_PRIM,
    sinalJanelaSegundos: SPEC_PRIM,
    horaCertaMinutos: SPEC_MINUTOS,
    horaCertaQuantidade: SPEC_PRIM,
    sinalHoraOrdem: SPEC_PRIM,
    supressaoSinalHoraMinutos: SPEC_PRIM,
    comerciaisModo: SPEC_PRIM, vinhetaPasta: SPEC_PRIM,
    espacamentoInsercaoVinhetaMusicas: SPEC_PRIM,
    repeticaoMinimaMusicaMinutos: SPEC_PRIM,
    repeticaoMinimaArtistaMinutos: SPEC_PRIM,
    pastasNovasNaRotacao: SPEC_PRIM
  });
  var SPEC_CORES = specObjeto({
    fundo: SPEC_PRIM, fundoCartao: SPEC_PRIM, texto: SPEC_PRIM,
    textoSuave: SPEC_PRIM, destaque: SPEC_PRIM,
    destaqueTexto: SPEC_PRIM, borda: SPEC_PRIM
  });
  /* Redes: mapa livre (v3.2.1), igual ao motor: chave nova
   * entra na ordem/caixa escritas; render valida a URL. */
  var SPEC_REDES = specMapa(SPEC_PRIM);
  var SPEC_HORA_CERTA = specObjeto({
    /* sinal null e forma gerada legitima (sem arquivo de sinal) */
    sinal: specNuloOu(SPEC_ITEM), horas: specMapa(SPEC_ITEM),
    minutos: specMapa(SPEC_ITEM), outros: SPEC_LISTA_ITEM
  });
  var SPEC_CONFIG = specObjeto({
    nome: SPEC_PRIM, slogan: SPEC_PRIM, mostrarNomeSlogan: SPEC_PRIM,
    fusoRadio: SPEC_PRIM, autoplay: SPEC_PRIM, volumePadrao: SPEC_PRIM,
    slidesSegundos: SPEC_PRIM, cores: SPEC_CORES, redes: SPEC_REDES,
    vinhetaACada: SPEC_PRIM, comerciaisMinutos: SPEC_MINUTOS,
    comerciaisPorIntervalo: SPEC_PRIM,
    janelaComercialSegundos: SPEC_PRIM, comerciais: SPEC_PRIM,
    horaCerta: SPEC_PRIM, horaCertaModo: SPEC_PRIM,
    horaCertaJanelaSegundos: SPEC_PRIM,
    sinal: SPEC_PRIM, sinalMinutos: SPEC_MINUTOS,
    sinalQuantidade: SPEC_PRIM, sinalModo: SPEC_PRIM,
    sinalJanelaSegundos: SPEC_PRIM,
    horaCertaMinutos: SPEC_MINUTOS,
    horaCertaQuantidade: SPEC_PRIM,
    sinalHoraOrdem: SPEC_PRIM,
    supressaoSinalHoraMinutos: SPEC_PRIM,
    comerciaisModo: SPEC_PRIM, vinhetaPasta: SPEC_PRIM,
    espacamentoInsercaoVinhetaMusicas: SPEC_PRIM,
    repeticaoMinimaMusicaMinutos: SPEC_PRIM,
    repeticaoMinimaArtistaMinutos: SPEC_PRIM,
    pastasNovasNaRotacao: SPEC_PRIM,
    insercoesAutomaticas: specLista(SPEC_REGRA, INSERCOES_MAX),
    blocos: specLista(SPEC_BLOCO, BLOCOS_MAX),
    eventos: SPEC_LISTA_EVENTO, programacao: SPEC_PROGRAMACAO
  });
  var SPEC_GRADE = specObjeto({
    musicas: SPEC_MAPA_LISTA_ITEM, vinhetas: SPEC_LISTA_ITEM,
    comerciais: SPEC_LISTA_ITEM, horaCerta: SPEC_HORA_CERTA,
    pastas: SPEC_MAPA_LISTA_ITEM, arquivos: specMapa(SPEC_ITEM),
    slides: specLista(SPEC_SLIDE), programacao: SPEC_PROGRAMACAO,
    geradoEm: SPEC_PRIM
  });

  /* Copias ja sanitizadas por esta copia do sanitizador: passar
   * a copia de volta nao retraversa (e mutacao de valor simples
   * na copia aparece, porque ela mesma e devolvida). */
  var copiasConhecidas =
    (typeof WeakMap === "function") ? new WeakMap() : null;
  function marcarCopiaConhecida(copia, spec) {
    if (!copiasConhecidas || !copia || typeof copia !== "object") return;
    var specs = copiasConhecidas.get(copia);
    if (!specs) { specs = Object.create(null); copiasConhecidas.set(copia, specs); }
    specs[spec.id] = true;
  }
  function copiaConhecida(valor, spec) {
    if (!copiasConhecidas || !valor || typeof valor !== "object") {
      return false;
    }
    var specs = copiasConhecidas.get(valor);
    return !!(specs && specs[spec.id]);
  }
  /* Documento marcado como ja sanitizado/conhecido (o app
   * marca config/grade depois de normalizar): motor devolve o
   * mesmo objeto sem retraversar, entao blocoEm/poolPasta
   * repetidos no caminho do app nao resanitizam a grade, e
   * mutacao de valor simples aparece (nao ha copia velha).
   * Entrada bruta NAO tem cache por identidade: mutacao
   * profunda entre chamadas (apagar grade.horaCerta.minutos
   * ["1305"], trocar lista de pasta) tem que valer na chamada
   * seguinte. Marcar e afirmar "isto ja e dado simples
   * conhecido"; quem marca dado com getter assume o risco. */
  var documentosMarcados =
    (typeof WeakMap === "function") ? new WeakMap() : null;
  function marcarDocumentoConhecido(valor, spec) {
    if (!documentosMarcados || !valor || typeof valor !== "object") {
      return false;
    }
    var specs = documentosMarcados.get(valor);
    if (!specs) {
      specs = Object.create(null);
      documentosMarcados.set(valor, specs);
    }
    specs[spec.id] = true;
    return true;
  }
  function documentoMarcado(valor, spec) {
    if (!documentosMarcados || !valor || typeof valor !== "object") {
      return false;
    }
    var specs = documentosMarcados.get(valor);
    return !!(specs && specs[spec.id]);
  }

  /* Nomes padrao de Object/Array.prototype: herdado deles nao e
   * campo do usuario (inclusive de outro realm, ex.: vm). */
  var NOMES_PROTO_PADRAO = Object.create(null);
  ["constructor", "toString", "valueOf", "hasOwnProperty",
   "isPrototypeOf", "propertyIsEnumerable", "toLocaleString",
   "__defineGetter__", "__defineSetter__", "__lookupGetter__",
   "__lookupSetter__", "__proto__", "length", "at", "concat",
   "copyWithin", "entries", "every", "fill", "filter", "find",
   "findIndex", "findLast", "findLastIndex", "flat", "flatMap",
   "forEach", "includes", "indexOf", "join", "keys", "lastIndexOf",
   "map", "pop", "push", "reduce", "reduceRight", "reverse",
   "shift", "slice", "some", "sort", "splice", "toReversed",
   "toSorted", "toSpliced", "unshift", "values", "with"
  ].forEach(function (nome) { NOMES_PROTO_PADRAO[nome] = true; });
  /* Info de prototipo compartilhado calculada UMA vez por
   * prototipo (WeakMap): 10 mil chaves herdadas x 1.000 blocos
   * nao enumera 10 milhoes de nomes; por objeto so conta
   * (total - sombreadas pelas proprias) e pega exemplos ate
   * o teto agregado. */
  var cacheInfoProto =
    (typeof WeakMap === "function") ? new WeakMap() : null;
  function infoPrototipo(valor) {
    var proto;
    try { proto = Object.getPrototypeOf(valor); } catch (e) { return null; }
    if (!proto || (typeof proto !== "object" &&
        typeof proto !== "function")) return null;
    if (cacheInfoProto && cacheInfoProto.has(proto)) {
      var infoCache = cacheInfoProto.get(proto);
      var totalAgora = -1;
      try {
        totalAgora = Object.getOwnPropertyNames(proto).length;
      } catch (eCache) { totalAgora = -1; }
      /* Poluicao posterior de Object.prototype muda a contagem:
       * cache velho nao esconde campo herdado novo (v3.1.2). */
      if (totalAgora === infoCache.totalNomes) return infoCache;
    }
    var nomes = [], conjunto = Object.create(null), total = 0;
    var nomesNaoIndice = [], totalNaoIndice = 0;
    try {
      Object.getOwnPropertyNames(proto).forEach(function (nome) {
        if (NOMES_PROTO_PADRAO[nome]) return;
        nomes.push(nome);
        conjunto[nome] = true;
        total += 1;
        var idx = Number(nome);
        if (!(String(idx) === nome && idx >= 0 &&
              Math.floor(idx) === idx)) {
          nomesNaoIndice.push(nome);
          totalNaoIndice += 1;
        }
      });
    } catch (e2) { /* prototipo ilegivel: sem info, campo proprio manda */ }
    var totalNomes = 0;
    try {
      totalNomes = Object.getOwnPropertyNames(proto).length;
    } catch (e3) { totalNomes = -1; }
    var info = { nomes: nomes, conjunto: conjunto, total: total,
                 nomesNaoIndice: nomesNaoIndice,
                 totalNaoIndice: totalNaoIndice,
                 totalNomes: totalNomes };
    if (cacheInfoProto) cacheInfoProto.set(proto, info);
    return info;
  }

  function novoAgregado() { return { total: 0, exemplos: [] }; }
  function novoEstadoDados() {
    return {
      memo: (typeof WeakMap === "function") ? new WeakMap() : null,
      pilha: [],
      avisar: SANITIZAR_AVISA,
      cortesSilenciosos: 0,
      desconhecidos: novoAgregado(),
      herdados: novoAgregado(),
      cortes: novoAgregado(),
      enumeracao: novoAgregado(),
      avisosElementoDias: 0,
      motivoInvalido: ESPERADO_DADO_SIMPLES
    };
  }
  function registrarAgregado(agregado, quantidade, exemplo, limite) {
    if (quantidade <= 0) return;
    agregado.total += quantidade;
    if (exemplo && agregado.exemplos.length < limite) {
      agregado.exemplos.push(exemploAgregado(exemplo));
    }
  }
  function registrarCorte(estado, campo, detalhe, omitidos) {
    /* Corte dentro de evento inativo/invalido retido nao e
     * nomeado (v3.1.5): omitido nomeado so de ativo. */
    if (!estado.avisar || estado.cortesSilenciosos) return;
    estado.cortes.total += 1;
    if (omitidos > 0) {
      estado.cortes.omitidos = (estado.cortes.omitidos || 0) + omitidos;
    }
    if (estado.cortes.exemplos.length < LIMITE_EXEMPLOS_CORTES) {
      var exemplo = (campo || "config/grade") + " (" + detalhe + ")";
      estado.cortes.exemplos.push(exemplo.length > 120
        ? cortarTexto(exemplo, 120) + "..." : exemplo);
    }
  }
  /* Herdados desconhecidos (fora da spec) de um objeto/mapa:
   * contagem aritmetica com a info cacheada do prototipo,
   * sem enumerar as chaves herdadas por objeto. */
  function registrarHerdadosDesconhecidos(estado, valor, campo,
      proprias, spec) {
    if (!estado.avisar) return;
    var info = infoPrototipo(valor);
    if (!info || !info.total) return;
    var sombreadas = 0, conhecidosHerdados = 0, i, nome;
    if (proprias) {
      var chavesProprias = Object.keys(proprias);
      for (i = 0; i < chavesProprias.length; i++) {
        if (info.conjunto[chavesProprias[i]]) sombreadas += 1;
      }
    }
    if (spec && spec.tipo === "objeto") {
      for (i = 0; i < spec.nomes.length; i++) {
        nome = spec.nomes[i];
        if (info.conjunto[nome] && !(proprias && proprias[nome])) {
          conhecidosHerdados += 1;
        }
      }
    }
    var quantidade = info.total - sombreadas - conhecidosHerdados;
    if (quantidade <= 0) return;
    var exemplo = null;
    if (estado.herdados.exemplos.length < LIMITE_EXEMPLOS_AGREGADO) {
      for (i = 0; i < info.nomes.length; i++) {
        nome = info.nomes[i];
        if (proprias && proprias[nome]) continue;
        if (spec && spec.tipo === "objeto" && spec.campos[nome]) continue;
        exemplo = (campo || "config/grade") + "." + nome;
        break;
      }
    }
    registrarAgregado(estado.herdados, quantidade, exemplo,
      LIMITE_EXEMPLOS_AGREGADO);
  }
  /* Campo herdado nomeado em lista (prototipo trocado):
   * agregado com info cacheada, sem enumerar a lista inteira
   * quando ela e gigante (confere so as chaves do prototipo,
   * ou as proprias se forem menos). Enumeracao que lanca
   * (Proxy ownKeys) vira aviso agregado proprio: os indices
   * conhecidos continuam lidos e valem se validos, entao o
   * aviso NAO diz invalido/padrao. */
  function registrarHerdadosLista(estado, valor, campo) {
    if (!estado.avisar) return;
    var info = infoPrototipo(valor);
    if (!info || !info.totalNaoIndice) return;
    var sombreadas = 0, propriasLista = null, i, k;
    try {
      if (valor.length < info.nomesNaoIndice.length) {
        propriasLista = Object.create(null);
        Object.getOwnPropertyNames(valor).forEach(function (nome) {
          propriasLista[nome] = true;
        });
        for (i = 0; i < info.nomesNaoIndice.length; i++) {
          if (propriasLista[info.nomesNaoIndice[i]]) sombreadas += 1;
        }
      } else {
        for (i = 0; i < info.nomesNaoIndice.length; i++) {
          k = info.nomesNaoIndice[i];
          if (Object.prototype.hasOwnProperty.call(valor, k)) {
            sombreadas += 1;
          }
        }
      }
    } catch (e) {
      registrarAgregado(estado.enumeracao, 1, campo || "config/grade",
        LIMITE_EXEMPLOS_AGREGADO);
      return;
    }
    var qtdHerdados = info.totalNaoIndice - sombreadas;
    if (qtdHerdados <= 0) return;
    var exemploHerdado = null;
    if (estado.herdados.exemplos.length < LIMITE_EXEMPLOS_AGREGADO) {
      for (i = 0; i < info.nomesNaoIndice.length; i++) {
        k = info.nomesNaoIndice[i];
        var propria = false;
        try {
          propria = propriasLista ? !!propriasLista[k]
            : Object.prototype.hasOwnProperty.call(valor, k);
        } catch (e2) { propria = false; }
        if (propria) continue;
        exemploHerdado = (campo || "config/grade") + "." + k;
        break;
      }
    }
    registrarAgregado(estado.herdados, qtdHerdados, exemploHerdado,
      LIMITE_EXEMPLOS_AGREGADO);
  }
  function objetoSimplesDados(valor) {
    try {
      var proto = Object.getPrototypeOf(valor);
      return proto === null || Object.getPrototypeOf(proto) === null;
    } catch (e) { return false; }
  }
  function novoOrcamento() {
    return { restantes: NOS_MAX_POR_CAMPO, corteAvisado: false };
  }
  function consumirOrcamento(estado, orcamento, campo) {
    if (orcamento.restantes <= 0) {
      if (!orcamento.corteAvisado) {
        orcamento.corteAvisado = true;
        registrarCorte(estado, campo,
          "limite de tamanho do campo atingido, resto omitido");
      }
      estado.motivoInvalido = "dado simples dentro do limite de tamanho";
      return false;
    }
    orcamento.restantes -= 1;
    return true;
  }
  function memoLer(estado, valor, spec) {
    if (!estado.memo) return null;
    var porSpec = estado.memo.get(valor);
    return (porSpec && (spec.id in porSpec)) ? porSpec[spec.id] : null;
  }
  function memoGravar(estado, valor, spec, copia) {
    if (!estado.memo) return;
    var porSpec = estado.memo.get(valor);
    if (!porSpec) {
      porSpec = Object.create(null);
      estado.memo.set(valor, porSpec);
    }
    porSpec[spec.id] = copia;
  }

  function sanitizarValor(valor, spec, estado, profundidade, campo,
      orcamento) {
    if (spec.tipo === "nuloOu") {
      if (valor === null) return null;
      return sanitizarValor(valor, spec.elemento, estado,
        profundidade, campo, orcamento);
    }
    if (spec.tipo === "prim") {
      if (valor === null || typeof valor === "string" ||
          typeof valor === "number" || typeof valor === "boolean") {
        return valor;
      }
      estado.motivoInvalido = ESPERADO_DADO_SIMPLES;
      return DADO_INVALIDO;
    }
    if (spec.tipo === "minutos" &&
        (valor === null || typeof valor !== "object")) {
      /* Nao-lista primitivo preservado p/ diagnostico
       * nomeado (ver specMinutos); resolver/app tratam
       * como campo invalido, igual ao Resumo. */
      return valor;
    }
    if (!valor || typeof valor !== "object") {
      estado.motivoInvalido = ESPERADO_DADO_SIMPLES;
      return DADO_INVALIDO;
    }
    if (copiaConhecida(valor, spec)) return valor;
    var memo = memoLer(estado, valor, spec);
    if (memo !== null) return memo;
    if (estado.pilha.indexOf(valor) >= 0) {
      estado.motivoInvalido = "dado simples sem ciclo de objetos";
      return DADO_INVALIDO;
    }
    if (profundidade > PROFUNDIDADE_MAX_DADOS) {
      estado.motivoInvalido =
        "dado simples dentro do limite de profundidade";
      return DADO_INVALIDO;
    }
    if (profundidade > 0 &&
        !consumirOrcamento(estado, orcamento, campo)) {
      return DADO_INVALIDO;
    }
    if (spec.tipo === "dias") {
      return sanitizarDias(valor, spec, estado, profundidade, campo,
        orcamento);
    }
    if (spec.tipo === "lista" || spec.tipo === "minutos") {
      return sanitizarLista(valor, spec, estado, profundidade, campo,
        orcamento);
    }
    if (spec.tipo === "eventos") {
      return sanitizarEventos(valor, spec, estado, profundidade, campo,
        orcamento);
    }
    if (spec.tipo === "mapa") {
      return sanitizarMapa(valor, spec, estado, profundidade, campo,
        orcamento);
    }
    return sanitizarObjeto(valor, spec, estado, profundidade, campo,
      orcamento);
  }

  function sanitizarObjeto(valor, spec, estado, profundidade, campo,
      orcamento) {
    var ehLista;
    try { ehLista = Array.isArray(valor); }
    catch (e) {
      estado.motivoInvalido = ESPERADO_LEGIVEL;
      return DADO_INVALIDO;
    }
    if (ehLista || !objetoSimplesDados(valor)) {
      estado.motivoInvalido = ESPERADO_DADO_SIMPLES;
      return DADO_INVALIDO;
    }
    var proprias = null;
    if (estado.avisar) {
      /* Enumera so os NOMES proprios (nunca o valor de campo
       * desconhecido) para contar/avisar agregado. */
      proprias = Object.create(null);
      var chaves = [];
      try { chaves = Object.getOwnPropertyNames(valor); }
      catch (e2) {
        /* Proxy ownKeys que lanca: campo desconhecido nao da
         * para enumerar, mas o conhecido abaixo ainda e lido
         * e vale se valido - aviso agregado proprio, sem
         * dizer invalido/padrao de regra que valeu. */
        registrarAgregado(estado.enumeracao, 1,
          campo || "config/grade", LIMITE_EXEMPLOS_AGREGADO);
      }
      for (var c = 0; c < chaves.length; c++) {
        proprias[chaves[c]] = true;
        if (!spec.campos[chaves[c]]) {
          registrarAgregado(estado.desconhecidos, 1,
            (campo || "config/grade") + "." + chaves[c],
            LIMITE_EXEMPLOS_AGREGADO);
        }
      }
      registrarHerdadosDesconhecidos(estado, valor, campo, proprias,
        spec);
    }
    estado.pilha.push(valor);
    var copia = Object.create(null); /* sem prototipo: campo ausente nao rele poluicao */
    for (var i = 0; i < spec.nomes.length; i++) {
      var nome = spec.nomes[i];
      var campoFilho = estado.avisar
        ? (campo ? campo + "." + nome : nome) : null;
      var descritor = null, descritorOk = true;
      try { descritor = Object.getOwnPropertyDescriptor(valor, nome); }
      catch (e3) { descritorOk = false; }
      if (!descritorOk) {
        if (estado.avisar) avisarDadoInvalido(campoFilho, ESPERADO_LEGIVEL);
        continue;
      }
      if (!descritor) {
        /* Ausente proprio: herdado (enumeravel ou nao, inclusive
         * Object.prototype poluido) nao entra e avisa nomeando. */
        if (estado.avisar) {
          try {
            if (nome in valor) {
              registrarAgregado(estado.herdados, 1, campoFilho,
                LIMITE_EXEMPLOS_AGREGADO);
            }
          } catch (e4) {
            avisarDadoInvalido(campoFilho, ESPERADO_LEGIVEL);
          }
        }
        continue;
      }
      var bruto;
      try { bruto = valor[nome]; }
      catch (e5) {
        if (estado.avisar) avisarDadoInvalido(campoFilho, ESPERADO_LEGIVEL);
        continue;
      }
      if (bruto === undefined) continue;
      var orcamentoFilho = profundidade === 0
        ? novoOrcamento() : orcamento;
      var limpo = sanitizarValor(bruto, spec.campos[nome], estado,
        profundidade + 1, campoFilho, orcamentoFilho);
      if (limpo === DADO_INVALIDO) {
        if (estado.avisar) {
          avisarDadoInvalido(campoFilho, estado.motivoInvalido);
        }
        continue;
      }
      Object.defineProperty(copia, nome, {
        value: limpo, enumerable: true,
        writable: true, configurable: true
      });
    }
    estado.pilha.pop();
    memoGravar(estado, valor, spec, copia);
    marcarCopiaConhecida(copia, spec);
    return copia;
  }

  function sanitizarLista(valor, spec, estado, profundidade, campo,
      orcamento) {
    var ehLista;
    try { ehLista = Array.isArray(valor); }
    catch (e) {
      estado.motivoInvalido = ESPERADO_LEGIVEL;
      return DADO_INVALIDO;
    }
    if (!ehLista) {
      estado.motivoInvalido = ESPERADO_DADO_SIMPLES;
      return DADO_INVALIDO;
    }
    var tamanho;
    try { tamanho = valor.length; } catch (e2) { tamanho = -1; }
    if (typeof tamanho !== "number" || !isFinite(tamanho) ||
        Math.floor(tamanho) !== tamanho || tamanho < 0) {
      estado.motivoInvalido = tamanho === -1
        ? ESPERADO_LEGIVEL : "lista dentro do limite de tamanho";
      return DADO_INVALIDO;
    }
    var mantidos = Math.min(tamanho, spec.maximo);
    if (tamanho > spec.maximo) {
      registrarCorte(estado, campo, tamanho + " entradas, valem as " +
        "primeiras " + mantidos + ", resto ignorado",
        tamanho - mantidos);
    }
    registrarHerdadosLista(estado, valor, campo);
    estado.pilha.push(valor);
    var copia = [];
    for (var i = 0; i < mantidos; i++) {
      if (spec.elemento.tipo !== "prim" && orcamento.restantes <= 0) {
        if (!orcamento.corteAvisado) {
          orcamento.corteAvisado = true;
          registrarCorte(estado, campo,
            "limite de tamanho do campo atingido, resto omitido");
        }
        break;
      }
      var presente;
      try {
        presente = Object.prototype.hasOwnProperty.call(valor, i);
      } catch (e4) { presente = false; }
      if (!presente) {
        /* Buraco vira ausente: valor herdado NAO e lido (igual
         * app/motor); se houver herdado, avisa agregado. */
        if (estado.avisar) {
          try {
            if (i in valor) {
              registrarAgregado(estado.herdados, 1,
                (campo || "config/grade") + "[" + i + "]",
                LIMITE_EXEMPLOS_AGREGADO);
            }
          } catch (e5) {
            avisarDadoInvalido((campo || "config/grade") + "[" + i + "]",
              ESPERADO_LEGIVEL);
          }
        }
        copia.push(undefined);
        continue;
      }
      var campoFilho = estado.avisar
        ? (campo || "config/grade") + "[" + i + "]" : null;
      var bruto;
      try { bruto = valor[i]; }
      catch (e6) {
        if (estado.avisar) avisarDadoInvalido(campoFilho, ESPERADO_LEGIVEL);
        copia.push(undefined);
        continue;
      }
      if (bruto === undefined) { copia.push(undefined); continue; }
      var limpo = sanitizarValor(bruto, spec.elemento, estado,
        profundidade + 1, campoFilho, orcamento);
      if (limpo === DADO_INVALIDO) {
        if (estado.avisar) {
          avisarDadoInvalido(campoFilho, estado.motivoInvalido);
        }
        copia.push(undefined);
        continue;
      }
      copia.push(limpo);
    }
    estado.pilha.pop();
    memoGravar(estado, valor, spec, copia);
    marcarCopiaConhecida(copia, spec);
    return copia;
  }

  /* Lista de eventos (v3.1.5): varredura O(n) ate
   * ITENS_MAX_LISTA entradas classificando cada evento ANTES
   * de sanitizar fundo. Valem os primeiros EVENTOS_MAX
   * eventos ATIVOS POR DIA DA SEMANA (ativo proprio
   * !== false e horario valido; evento de varios dias
   * conta em cada dia dele) e ate EVENTOS_MAX inativos/
   * invalidos retidos; inativo/invalido/dia errado nao
   * consome o teto do dia nem o de passos, entao ativo
   * depois de milhares de inativos continua valendo.
   * Ativo alem do teto do dia dele e omitido e
   * nomeado no corte agregado; inativo alem do retido e
   * passo de inativo alem de PASSOS_MAX_POR_EVENTO sao
   * cortados sem nomear (omitido nomeado so de ativo/passo
   * ativo). _indice guarda a posicao original para o aviso
   * nomear o evento certo mesmo com corte no meio da lista. */
  function horarioEventoValido(valor) {
    if (typeof valor !== "string" || valor.length > 32) return false;
    var m = /^(\d{1,2}):(\d{2})$/.exec(valor.trim());
    return !!m && Number(m[1]) <= 23 && Number(m[2]) <= 59;
  }
  /* Mascara de dias do evento ativo bruto (0 = inativo/
   * invalido): sem dia valido vale todos os dias, igual ao
   * motor/sanitizador de dias. */
  function eventoMascaraAtivaBruto(bruto) {
    if (!bruto || typeof bruto !== "object" || Array.isArray(bruto) ||
        !objetoSimplesDados(bruto)) return 0;
    try {
      if (Object.getOwnPropertyDescriptor(bruto, "ativo") &&
          bruto.ativo === false) return 0;
    } catch (e) { /* ilegivel: sanitizador avisa e vale ativo */ }
    try {
      if (!Object.getOwnPropertyDescriptor(bruto, "horario") ||
          !horarioEventoValido(bruto.horario)) return 0;
    } catch (e2) { return 0; }
    var mascara = 0;
    try {
      if (Object.getOwnPropertyDescriptor(bruto, "dias")) {
        var dias = bruto.dias;
        if (Array.isArray(dias)) {
          var limite = Math.min(dias.length, ITENS_MAX_LISTA);
          for (var i = 0; i < limite && mascara !== 127; i++) {
            var d;
            try { d = dias[i]; } catch (e3) { continue; }
            if (typeof d === "number" && d >= 0 && d <= 6 &&
                Math.floor(d) === d) mascara |= 1 << d;
          }
        }
      }
    } catch (e4) { mascara = 0; }
    return mascara || 127;
  }
  function mascaraQuotaCheia(mascara, porDia, teto) {
    for (var dia = 0; dia < 7; dia++) {
      if ((mascara & (1 << dia)) && porDia[dia] >= teto) return true;
    }
    return false;
  }
  function mascaraRegistrar(mascara, porDia, quantidade) {
    for (var dia = 0; dia < 7; dia++) {
      if (mascara & (1 << dia)) porDia[dia] += quantidade;
    }
  }
  function sanitizarEventos(valor, spec, estado, profundidade, campo,
      orcamento) {
    var ehLista;
    try { ehLista = Array.isArray(valor); }
    catch (e) {
      estado.motivoInvalido = ESPERADO_LEGIVEL;
      return DADO_INVALIDO;
    }
    if (!ehLista) {
      estado.motivoInvalido = ESPERADO_DADO_SIMPLES;
      return DADO_INVALIDO;
    }
    var tamanho;
    try { tamanho = valor.length; } catch (e2) { tamanho = -1; }
    if (typeof tamanho !== "number" || !isFinite(tamanho) ||
        Math.floor(tamanho) !== tamanho || tamanho < 0) {
      estado.motivoInvalido = tamanho === -1
        ? ESPERADO_LEGIVEL : "lista dentro do limite de tamanho";
      return DADO_INVALIDO;
    }
    var varridos = Math.min(tamanho, ITENS_MAX_LISTA);
    if (tamanho > varridos) {
      registrarCorte(estado, campo, tamanho + " eventos, varridas " +
        "as primeiras " + varridos + " entradas, resto nao varrido");
    }
    registrarHerdadosLista(estado, valor, campo);
    estado.pilha.push(valor);
    var copia = [];
    var ativosPorDia = [0, 0, 0, 0, 0, 0, 0];
    var inativosRetidos = 0, ativosOmitidos = 0;
    for (var i = 0; i < varridos; i++) {
      var presente;
      try {
        presente = Object.prototype.hasOwnProperty.call(valor, i);
      } catch (e3) { presente = false; }
      if (!presente) {
        if (estado.avisar) {
          try {
            if (i in valor) {
              registrarAgregado(estado.herdados, 1,
                (campo || "config/grade") + "[" + i + "]",
                LIMITE_EXEMPLOS_AGREGADO);
            }
          } catch (e4) {
            avisarDadoInvalido((campo || "config/grade") + "[" + i + "]",
              ESPERADO_LEGIVEL);
          }
        }
        if (inativosRetidos < EVENTOS_MAX) {
          inativosRetidos += 1;
          copia.push(undefined);
        }
        continue;
      }
      var campoFilho = estado.avisar
        ? (campo || "config/grade") + "[" + i + "]" : null;
      var bruto;
      try { bruto = valor[i]; }
      catch (e5) {
        if (estado.avisar) avisarDadoInvalido(campoFilho, ESPERADO_LEGIVEL);
        if (inativosRetidos < EVENTOS_MAX) {
          inativosRetidos += 1;
          copia.push(undefined);
        }
        continue;
      }
      if (bruto === undefined) {
        if (inativosRetidos < EVENTOS_MAX) {
          inativosRetidos += 1;
          copia.push(undefined);
        }
        continue;
      }
      var mascaraAtiva = eventoMascaraAtivaBruto(bruto);
      var ativo = mascaraAtiva !== 0;
      if (ativo && mascaraQuotaCheia(mascaraAtiva, ativosPorDia,
          EVENTOS_MAX)) {
        ativosOmitidos += 1;
        continue;
      }
      if (!ativo && inativosRetidos >= EVENTOS_MAX) continue;
      if (orcamento.restantes <= 0) {
        if (!orcamento.corteAvisado) {
          orcamento.corteAvisado = true;
          registrarCorte(estado, campo,
            "limite de tamanho do campo atingido, resto omitido");
        }
        if (ativo) ativosOmitidos += 1;
        continue;
      }
      if (ativo) mascaraRegistrar(mascaraAtiva, ativosPorDia, 1);
      else inativosRetidos += 1;
      if (!ativo) estado.cortesSilenciosos += 1;
      var limpo = sanitizarValor(bruto, spec.elemento, estado,
        profundidade + 1, campoFilho, orcamento);
      if (!ativo) estado.cortesSilenciosos -= 1;
      if (limpo === DADO_INVALIDO) {
        if (estado.avisar) {
          avisarDadoInvalido(campoFilho, estado.motivoInvalido);
        }
        copia.push(undefined);
        continue;
      }
      if (limpo && typeof limpo === "object" && !Array.isArray(limpo)) {
        try {
          Object.defineProperty(limpo, "_indice", {
            value: i, enumerable: true,
            writable: true, configurable: true
          });
        } catch (e6) { /* copia congelada compartilhada: sem indice */ }
      }
      copia.push(limpo);
    }
    estado.pilha.pop();
    if (ativosOmitidos) {
      registrarCorte(estado, campo, ativosOmitidos +
        " evento(s) ativo(s) omitido(s) alem de " + EVENTOS_MAX +
        " ativos por dia, valem os primeiros ativos de cada " +
        "dia (inativo/dia errado nao consomem o teto do dia)",
        ativosOmitidos);
    }
    memoGravar(estado, valor, spec, copia);
    marcarCopiaConhecida(copia, spec);
    return copia;
  }

  /* dias de bloco/evento: devolve so dias unicos 0-6, na ordem
   * da primeira ocorrencia (v3.1.1). Lista gigante repetida
   * nao e copiada: para de ler quando os 7 dias ja apareceram
   * e nunca le alem das primeiras ITENS_MAX_LISTA entradas
   * (teto igual ao das outras listas). Duplicado/invalido/
   * buraco/ilegivel removido vira UM corte agregado nomeando
   * o campo (exemplos com teto, nao um aviso por bloco);
   * elemento invalido/ilegivel tambem avisa nomeando o
   * indice, com teto por documento. Lista sem nenhum dia
   * valido devolve []: bloco/evento sem dias vale todos os
   * dias (igual ao app antes; no motor direto, dias so
   * invalido antes nunca casava). Buraco com valor herdado
   * nao entra (igual as outras listas) e avisa agregado. */
  function sanitizarDias(valor, spec, estado, profundidade, campo,
      orcamento) {
    var ehLista;
    try { ehLista = Array.isArray(valor); }
    catch (e) {
      estado.motivoInvalido = ESPERADO_LEGIVEL;
      return DADO_INVALIDO;
    }
    if (!ehLista) {
      estado.motivoInvalido = ESPERADO_DADO_SIMPLES;
      return DADO_INVALIDO;
    }
    var tamanho;
    try { tamanho = valor.length; } catch (e2) { tamanho = -1; }
    if (typeof tamanho !== "number" || !isFinite(tamanho) ||
        Math.floor(tamanho) !== tamanho || tamanho < 0) {
      estado.motivoInvalido = tamanho === -1
        ? ESPERADO_LEGIVEL : "lista dentro do limite de tamanho";
      return DADO_INVALIDO;
    }
    registrarHerdadosLista(estado, valor, campo);
    var limiteLeituraRapida = Math.min(tamanho, ITENS_MAX_LISTA);
    if (limiteLeituraRapida > 1000) {
      /* Lista gigante: indexOf nativo por dia (loop JS em
       * vm/navegador lento nao pode varrer 10M de dias).
       * Candidato conferido como proprio (buraco herdado
       * nao entra); getter que lanca ou enxurrada de
       * candidatos herdados cai para a varredura manual
       * abaixo, que avisa por indice. Sem aviso por
       * elemento invalido aqui: o corte agregado nomeia. */
      var posicoes = [], rapidoOk = true, candidatosHerdados = 0;
      var primeiroHerdado = -1;
      try {
        /* Teto ANTES do indexOf (v3.1.2): lista esparsa gigante
         * (length enorme, buracos) nao varre alem do limite -
         * indexOf sem fim lia a lista inteira. Slice limitado
         * preserva buracos e posicoes. */
        var fonteRapida = tamanho > limiteLeituraRapida
          ? valor.slice(0, limiteLeituraRapida) : valor;
        for (var diaBusca = 0; diaBusca < 7 && rapidoOk; diaBusca++) {
          var pos = fonteRapida.indexOf(diaBusca);
          while (pos >= 0 && pos < limiteLeituraRapida &&
                 !Object.prototype.hasOwnProperty.call(valor, pos)) {
            candidatosHerdados += 1;
            if (primeiroHerdado < 0) primeiroHerdado = pos;
            if (candidatosHerdados > 1000) { rapidoOk = false; break; }
            pos = fonteRapida.indexOf(diaBusca, pos + 1);
          }
          if (rapidoOk && pos >= 0 && pos < limiteLeituraRapida) {
            posicoes.push([pos, diaBusca]);
          }
        }
      } catch (eRapido) { rapidoOk = false; }
      if (rapidoOk) {
        posicoes.sort(function (a, b) { return a[0] - b[0]; });
        var copiaRapida = posicoes.map(function (p) { return p[1]; });
        if (candidatosHerdados > 0 && estado.avisar) {
          registrarAgregado(estado.herdados, candidatosHerdados,
            (campo || "config/grade") + "[" + primeiroHerdado + "]",
            LIMITE_EXEMPLOS_AGREGADO);
        }
        if (tamanho > copiaRapida.length) {
          registrarCorte(estado, campo, tamanho +
            " entradas, valem dias unicos 0-6 (" +
            (copiaRapida.length ? copiaRapida.join(",")
              : "nenhum dia valido") + "), " +
            (tamanho - copiaRapida.length) +
            " duplicado(s)/invalido(s) removido(s)");
        }
        memoGravar(estado, valor, spec, copiaRapida);
        marcarCopiaConhecida(copiaRapida, spec);
        return copiaRapida;
      }
    }
    /* Varredura manual: prototipo comum e Array.prototype sem
     * indice plantado = valor valido lido e proprio (buraco
     * le undefined). Prototipo trocado/Proxy/polido confere
     * propriedade propria de cada elemento. */
    var cuidadoso = true;
    try {
      if (Object.getPrototypeOf(valor) === Array.prototype) {
        cuidadoso = false;
        var nomesProto = Object.getOwnPropertyNames(Array.prototype);
        for (var np = 0; np < nomesProto.length; np++) {
          var idxProto = Number(nomesProto[np]);
          if (String(idxProto) === nomesProto[np] && idxProto >= 0 &&
              Math.floor(idxProto) === idxProto) {
            cuidadoso = true;
            break;
          }
        }
      }
    } catch (e3) { cuidadoso = true; }
    var limiteLeitura = Math.min(tamanho, ITENS_MAX_LISTA);
    var mascara = 0, copia = [];
    var duplicados = 0, invalidos = 0, ilegiveis = 0, herdados = 0;
    var lidos = 0;
    estado.pilha.push(valor);
    for (var i = 0; i < limiteLeitura; i++) {
      lidos = i + 1;
      var bruto, lancou = false;
      try { bruto = valor[i]; } catch (e4) { lancou = true; }
      if (lancou) {
        ilegiveis += 1;
        if (estado.avisar &&
            estado.avisosElementoDias < LIMITE_AVISOS_DADOS) {
          estado.avisosElementoDias += 1;
          avisarDadoInvalido((campo || "config/grade") + "[" + i + "]",
            ESPERADO_LEGIVEL);
        }
        continue;
      }
      if (typeof bruto !== "number" || bruto < 0 || bruto > 6 ||
          Math.floor(bruto) !== bruto) {
        /* Buraco com herdado (so no caminho cuidadoso): o
         * valor herdado nao entra, igual as outras listas. */
        var ehHerdado = false;
        if (cuidadoso && estado.avisar) {
          try {
            ehHerdado = !Object.prototype.hasOwnProperty
              .call(valor, i) && (i in valor);
          } catch (e5) { ehHerdado = false; }
        }
        if (ehHerdado) {
          herdados += 1;
          registrarAgregado(estado.herdados, 1,
            (campo || "config/grade") + "[" + i + "]",
            LIMITE_EXEMPLOS_AGREGADO);
        } else {
          invalidos += 1;
          if (estado.avisar && bruto !== undefined &&
              estado.avisosElementoDias < LIMITE_AVISOS_DADOS) {
            estado.avisosElementoDias += 1;
            avisarDadoInvalido((campo || "config/grade") + "[" + i + "]",
              "dia da semana de 0 a 6");
          }
        }
        continue;
      }
      var bit = 1 << bruto;
      if (mascara & bit) { duplicados += 1; continue; }
      if (cuidadoso) {
        var proprio = false, proprioLancou = false;
        try {
          proprio = Object.prototype.hasOwnProperty.call(valor, i);
        } catch (e6) { proprioLancou = true; }
        if (!proprio) {
          var temHerdado = false;
          if (!proprioLancou) {
            try { temHerdado = i in valor; } catch (e7) { /* ok */ }
          }
          if (temHerdado) {
            herdados += 1;
            if (estado.avisar) {
              registrarAgregado(estado.herdados, 1,
                (campo || "config/grade") + "[" + i + "]",
                LIMITE_EXEMPLOS_AGREGADO);
            }
          } else {
            ilegiveis += 1;
            if (estado.avisar &&
                estado.avisosElementoDias < LIMITE_AVISOS_DADOS) {
              estado.avisosElementoDias += 1;
              avisarDadoInvalido((campo || "config/grade") + "[" + i + "]",
                ESPERADO_LEGIVEL);
            }
          }
          continue;
        }
      }
      mascara |= bit;
      copia.push(bruto === 0 ? 0 : bruto);
      if (mascara === 127) break; /* 0-6 completos: resto nao muda */
    }
    estado.pilha.pop();
    var removidos = tamanho - copia.length;
    if (removidos > 0) {
      var detalhe = tamanho + " entradas, valem dias unicos 0-6 (" +
        (copia.length ? copia.join(",") : "nenhum dia valido") + ")";
      if (lidos < tamanho) {
        detalhe += ", resto ignorado sem ler (" +
          (tamanho - lidos) + " entradas alem das " + lidos +
          " lidas)";
      } else {
        var partes = [];
        if (duplicados) partes.push(duplicados + " duplicado(s)");
        if (invalidos) partes.push(invalidos + " invalido(s)");
        if (ilegiveis) partes.push(ilegiveis + " ilegivel(is)");
        if (herdados) partes.push(herdados + " herdado(s)");
        detalhe += ", removido(s): " + partes.join(", ");
      }
      registrarCorte(estado, campo, detalhe);
    }
    memoGravar(estado, valor, spec, copia);
    marcarCopiaConhecida(copia, spec);
    return copia;
  }

  function sanitizarMapa(valor, spec, estado, profundidade, campo,
      orcamento) {
    var ehLista;
    try { ehLista = Array.isArray(valor); }
    catch (e) {
      estado.motivoInvalido = ESPERADO_LEGIVEL;
      return DADO_INVALIDO;
    }
    if (ehLista || !objetoSimplesDados(valor)) {
      estado.motivoInvalido = ESPERADO_DADO_SIMPLES;
      return DADO_INVALIDO;
    }
    var chaves;
    try { chaves = Object.getOwnPropertyNames(valor); }
    catch (e2) {
      estado.motivoInvalido = ESPERADO_LEGIVEL;
      return DADO_INVALIDO;
    }
    var mantidas = Math.min(chaves.length, ITENS_MAX_LISTA);
    if (chaves.length > ITENS_MAX_LISTA) {
      registrarCorte(estado, campo, chaves.length + " entradas, " +
        "valem as primeiras " + mantidas + ", resto ignorado",
        chaves.length - mantidas);
    }
    if (estado.avisar) {
      var info = infoPrototipo(valor);
      if (info && info.total > 0) {
        var proprias = Object.create(null);
        for (var p = 0; p < chaves.length; p++) proprias[chaves[p]] = true;
        registrarHerdadosDesconhecidos(estado, valor, campo, proprias,
          null);
      }
    }
    estado.pilha.push(valor);
    var copia = Object.create(null); /* sem prototipo: campo ausente nao rele poluicao */
    for (var i = 0; i < mantidas; i++) {
      if (spec.elemento.tipo !== "prim" && orcamento.restantes <= 0) {
        if (!orcamento.corteAvisado) {
          orcamento.corteAvisado = true;
          registrarCorte(estado, campo,
            "limite de tamanho do campo atingido, resto omitido");
        }
        break;
      }
      var chave = chaves[i];
      var campoFilho = estado.avisar
        ? (campo || "config/grade") + "." + chave : null;
      var bruto;
      try { bruto = valor[chave]; }
      catch (e3) {
        if (estado.avisar) avisarDadoInvalido(campoFilho, ESPERADO_LEGIVEL);
        continue;
      }
      if (bruto === undefined) continue;
      var limpo = sanitizarValor(bruto, spec.elemento, estado,
        profundidade + 1, campoFilho, orcamento);
      if (limpo === DADO_INVALIDO) {
        if (estado.avisar) {
          avisarDadoInvalido(campoFilho, estado.motivoInvalido);
        }
        continue;
      }
      /* defineProperty: pasta "__proto__"/"constructor" vira
       * campo proprio, nao troca prototipo nem herda. */
      Object.defineProperty(copia, chave, {
        value: limpo, enumerable: true,
        writable: true, configurable: true
      });
    }
    estado.pilha.pop();
    memoGravar(estado, valor, spec, copia);
    marcarCopiaConhecida(copia, spec);
    return copia;
  }

  function emitirAgregados(estado, campo) {
    if (!estado.avisar) return;
    var d = estado.desconhecidos;
    if (d.total > 0) {
      avisarConfig(campo, "somente campos conhecidos (" + d.total +
        " campo(s) desconhecido(s) omitido(s) sem ler o valor: " +
        d.exemplos.join(", ") +
        (d.total > d.exemplos.length
          ? ", e mais " + (d.total - d.exemplos.length) + " outro(s)"
          : "") + ")");
    }
    var h = estado.herdados;
    if (h.total > 0) {
      avisarConfig(campo, "dado simples proprio (" + h.total +
        " campo(s) herdado(s) via prototipo omitido(s): " +
        h.exemplos.join(", ") +
        (h.total > h.exemplos.length
          ? ", e mais " + (h.total - h.exemplos.length) + " outro(s)"
          : "") + "; nao entra como campo proprio e campo " +
        "conhecido ausente vale o padrao)");
    }
    var en = estado.enumeracao;
    if (en.total > 0) {
      avisarTextoLivre(en.total + " campo(s) sem enumerar campos " +
        "desconhecidos (a enumeracao lancou erro: " +
        en.exemplos.join(", ") +
        (en.total > en.exemplos.length
          ? ", e mais " + (en.total - en.exemplos.length) + " outro(s)"
          : "") +
        "); os campos conhecidos foram lidos e valem se validos.");
    }
    var c = estado.cortes;
    if (c.total > 0) {
      /* Total primeiro e so 3 exemplos: o aviso cortado em
       * 600 nao pode esconder quantos cortes foram. */
      var exemplosCorte = c.exemplos.slice(0, 3);
      avisarConfig(campo, "lista/objeto dentro do limite (total de " +
        c.total + " corte(s)" +
        (c.omitidos ? ", " + c.omitidos +
          " entrada(s) omitida(s) no total" : "") +
        "; corte(s): " +
        exemplosCorte.join("; ") +
        (c.total > exemplosCorte.length
          ? "; e mais " + (c.total - exemplosCorte.length) + " corte(s)"
          : "") + ")");
    }
  }

  /* Entrada de documento (config/grade/programacao): orcamento
   * proprio por documento e por campo de topo; qualquer outra
   * coisa vale como {} (padrao), com aviso no app. */
  function sanitizarDocumento(valor, spec, campo) {
    if (valor === undefined) return {};
    if (copiaConhecida(valor, spec)) return valor;
    if (documentoMarcado(valor, spec)) return valor;
    var estado = novoEstadoDados();
    var limpo = sanitizarValor(valor, spec, estado, 0,
      SANITIZAR_AVISA ? campo : null, novoOrcamento());
    emitirAgregados(estado, campo);
    if (limpo === DADO_INVALIDO || !limpo ||
        typeof limpo !== "object" || Array.isArray(limpo)) {
      if (SANITIZAR_AVISA) {
        avisarDadoInvalido(campo, estado.motivoInvalido);
      }
      return {};
    }
    return limpo;
  }
  function lerGlobalSeguro(nome, campo) {
    try { return window[nome]; }
    catch (e) {
      avisarDadoInvalido(campo, ESPERADO_LEGIVEL);
      return undefined;
    }
  }
  function copiarCampos(destino, origem) {
    Object.keys(origem).forEach(function (k) {
      Object.defineProperty(destino, k, {
        value: origem[k], enumerable: true,
        writable: true, configurable: true
      });
    });
  }
  /* Surrogate solto -> U+FFFD (v3.1.2 nome/slogan/URL;
   * v3.1.3 tambem titulo de musica/slide e nome de evento).
   * Texto valido (emoji inteiro) volta igual, sem aviso. */
  function limparSurrogate(texto) {
    var valor = String(texto);
    var limpo = null;
    for (var i = 0; i < valor.length; i++) {
      var codigo = valor.charCodeAt(i);
      if (codigo >= 0xD800 && codigo <= 0xDBFF) {
        var prox = i + 1 < valor.length
          ? valor.charCodeAt(i + 1) : 0;
        if (prox >= 0xDC00 && prox <= 0xDFFF) {
          if (limpo !== null) limpo += valor[i] + valor[i + 1];
          i += 1;
        } else {
          if (limpo === null) limpo = valor.slice(0, i);
          limpo += "\uFFFD";
        }
      } else if (codigo >= 0xDC00 && codigo <= 0xDFFF) {
        if (limpo === null) limpo = valor.slice(0, i);
        limpo += "\uFFFD";
      } else if (limpo !== null) {
        limpo += valor[i];
      }
    }
    return limpo;
  }
  function campoTexto(campo, valor, padrao, avisar) {
    if (typeof valor === "string") {
      var limpo = limparSurrogate(valor);
      if (limpo !== null) {
        avisarTextoLivre(campo + " com surrogate solto: trocado " +
          "por U+FFFD; confira o texto no config.js.");
        return limpo;
      }
      return valor;
    }
    if (valor !== undefined) (avisar || avisarConfig)(campo, "texto");
    return padrao;
  }
  function campoBooleano(campo, valor, padrao, avisar) {
    if (typeof valor === "boolean") return valor;
    if (valor !== undefined) {
      (avisar || avisarConfig)(campo, "true ou false");
    }
    return padrao;
  }
  /* Numero (v3.2.1, igual ao motor): fracao em campo
   * inteiro, texto/true e abaixo do minimo sao invalidos
   * nomeados (vale o padrao/nivel seguinte, sem converter
   * 15.9/"quinze" em silencio); acima do teto corta no
   * teto nomeando o corte. */
  function campoNumero(campo, valor, padrao, minimo, maximo,
      avisar, inteiro, semCorte) {
    if (valor === undefined) return padrao;
    if (typeof valor !== "number" || !isFinite(valor) ||
        (inteiro && Math.floor(valor) !== valor) ||
        valor < minimo ||
        (semCorte && valor > maximo)) {
      (avisar || avisarConfig)(campo,
        (inteiro ? "numero inteiro entre " : "numero entre ") +
        minimo + " e " + maximo);
      return padrao;
    }
    if (valor > maximo) {
      (avisar || avisarConfig)(campo,
        (inteiro ? "numero inteiro entre " : "numero entre ") +
        minimo + " e " + maximo +
        " (cortado no teto " + maximo + ", igual ao motor)");
      return maximo;
    }
    return valor;
  }
  /* Lista de minutos de marca: comerciaisMinutos e
   * sinalMinutos/horaCertaMinutos aceitam 0-59 (v3.2.0;
   * comercial no :00 coincide com sinal/hora e perde a
   * prioridade). Tipo errado (15 sem colchetes, "15")
   * volta ao padrao com aviso nomeando; lista vazia e
   * escolha valida (sem marcas). Teto unificado: valem
   * as primeiras minutosListaMax entradas. */
  function campoMinutos(campo, valor, padrao, avisar, minimo) {
    if (minimo === undefined) minimo = 0;
    if (valor === undefined) return padrao;
    if (!Array.isArray(valor)) {
      (avisar || avisarConfig)(campo, "lista como [15, 30, 45]");
      return padrao;
    }
    var validos = [], vistos = Object.create(null), invalidos = false;
    if (valor.length > TETOS.minutosListaMax) {
      (avisar || avisarConfig)(campo, "lista de ate " +
        TETOS.minutosListaMax + " minutos (valem os primeiros " +
        TETOS.minutosListaMax + ", resto ignorado igual ao motor)");
    }
    valor.slice(0, TETOS.minutosListaMax).forEach(function (m) {
      /* 15.9 nao vira 15: entrada invalida nomeada. */
      if (typeof m === "number" && isFinite(m) &&
          Math.floor(m) === m && m >= minimo && m <= 59) {
        /* Duplicada deduplica sem aviso (v3.2.2, motor). */
        if (!vistos[m]) { vistos[m] = true; validos.push(m); }
      } else { invalidos = true; }
    });
    if (invalidos) {
      (avisar || avisarConfig)(campo,
        "lista de minutos de " + minimo + " a 59");
    }
    if (valor.length && !validos.length) return padrao;
    return validos.sort(function (a, b) { return a - b; });
  }
  /* Numero com teto unificado (v3.2.1, igual ao motor):
   * acima do teto corta no teto nomeando; fracao em
   * campo inteiro, texto/true e abaixo do minimo sao
   * invalidos nomeados e voltam ao padrao/nivel
   * seguinte, sem converter nem grudar no minimo. */
  function campoNumeroLimitado(campo, valor, padrao, minimo,
      maximo, inteiro, avisar) {
    if (valor === undefined) return padrao;
    if (typeof valor !== "number" || !isFinite(valor) ||
        (inteiro && Math.floor(valor) !== valor) ||
        valor < minimo) {
      (avisar || avisarConfig)(campo,
        (inteiro ? "numero inteiro entre " : "numero entre ") +
        minimo + " e " + maximo);
      return padrao;
    }
    if (valor > maximo) {
      (avisar || avisarConfig)(campo,
        (inteiro ? "numero inteiro entre " : "numero entre ") +
        minimo + " e " + maximo +
        " (cortado no teto " + maximo + ", igual ao motor)");
      return maximo;
    }
    return valor;
  }
  function campoEnum(campo, valor, validos, padrao, avisar) {
    if (valor === undefined) return padrao;
    if (validos.indexOf(valor) >= 0) return valor;
    (avisar || avisarConfig)(campo,
      validos.map(function (v) { return '"' + v + '"'; }).join(" ou "));
    return padrao;
  }
  function campoObjeto(campo, valor) {
    if (valor === undefined) return {};
    if (!objetoSimples(valor)) {
      avisarConfig(campo, "objeto { ... }");
      return {};
    }
    return valor;
  }
  function horarioValido(valor, permitir24) {
    if (typeof valor !== "string") return false;
    var m = /^(\d{1,2}):(\d{2})$/.exec(valor.trim());
    if (!m) return false;
    var h = parseInt(m[1], 10), min = parseInt(m[2], 10);
    if (min > 59) return false;
    return h < 24 || (permitir24 && h === 24 && min === 0);
  }
  var BLOCOS_PADRAO_APP = [
    { nome: "Madrugada", inicio: "00:00", fim: "05:00", dias: [0, 1, 2, 3, 4, 5, 6], pasta: "madrugada" },
    { nome: "Manha", inicio: "05:00", fim: "12:00", dias: [0, 1, 2, 3, 4, 5, 6], pasta: "manha" },
    { nome: "Tarde", inicio: "12:00", fim: "18:00", dias: [0, 1, 2, 3, 4, 5, 6], pasta: "tarde" },
    { nome: "Noite", inicio: "18:00", fim: "24:00", dias: [0, 1, 2, 3, 4, 5, 6], pasta: "noite" }
  ];
  function corValida(cor) {
    var c = String(cor).trim();
    return /^#(?:[0-9a-f]{3,4}|[0-9a-f]{6}|[0-9a-f]{8})$/i
        .test(c) ||
      /^(?:rgb|rgba|hsl|hsla)\(\s*[\d.,%\s/]+\)$/i.test(c) ||
      /^[a-z]+$/i.test(c);
  }
  function normalizarBloco(bloco, indice, agregador) {
    var campo = "config.blocos[" + indice + "]";
    var avisar = agregador
      ? function (c, e) { agregador.registrar(c, e); } : avisarConfig;
    var saida = {};
    copiarCampos(saida, bloco);
    saida.nome = campoTexto(campo + ".nome", bloco.nome,
      "Programacao", avisar);
    if (!horarioValido(bloco.inicio, false)) {
      if (bloco.inicio !== undefined) avisar(campo + ".inicio", 'horario "HH:MM"');
      saida.inicio = "00:00";
    }
    if (!horarioValido(bloco.fim, true)) {
      if (bloco.fim !== undefined) avisar(campo + ".fim", 'horario "HH:MM"');
      saida.fim = "24:00";
    }
    /* dias ja vem deduplicado 0-6 do sanitizador; mascara aqui
     * e defesa barata (sem filter/indexOf em lista gigante). */
    var dias = [], mascaraDias = 0;
    if (Array.isArray(bloco.dias)) {
      for (var d = 0; d < bloco.dias.length && mascaraDias !== 127;
           d++) {
        var dia = bloco.dias[d];
        if (typeof dia === "number" && dia >= 0 && dia <= 6 &&
            Math.floor(dia) === dia && !(mascaraDias & (1 << dia))) {
          mascaraDias |= 1 << dia;
          dias.push(dia === 0 ? 0 : dia);
        }
      }
    }
    if (!dias.length) {
      if (bloco.dias !== undefined) avisar(campo + ".dias", "lista de 0 a 6");
      dias = [0, 1, 2, 3, 4, 5, 6];
    }
    saida.dias = dias;
    saida.pasta = campoTexto(campo + ".pasta", bloco.pasta, "todas",
      avisar);
    /* Bloco sobrescreve qualquer campo (legado e novo).
     * Tipo errado/fracao/"false" em texto no bloco apaga
     * o campo do bloco (avisa nomeando) e vale o
     * global/padrao no motor - nunca inverte nem liga em
     * silencio (v3.2.1: bloco comerciais:"false" sobre
     * global false nao religa). Acima do teto corta no
     * teto nomeando, igual ao motor. */
    function campoBloco(nome, validar) {
      if (bloco[nome] === undefined) return;
      var v = validar(campo + "." + nome, bloco[nome]);
      if (v === undefined) delete saida[nome];
      else saida[nome] = v;
    }
    function boolBloco(c, v) {
      if (typeof v === "boolean") return v;
      avisar(c, "true ou false");
      return undefined;
    }
    function enumBloco(validos) {
      return function (c, v) {
        if (validos.indexOf(v) >= 0) return v;
        avisar(c, validos.map(function (x) {
          return '"' + x + '"';
        }).join(" ou "));
        return undefined;
      };
    }
    function numeroBloco(minimo, maximo, inteiro) {
      return function (c, v) {
        if (typeof v !== "number" || !isFinite(v) ||
            (inteiro && Math.floor(v) !== v) || v < minimo) {
          avisar(c, (inteiro ? "numero inteiro entre "
            : "numero entre ") + minimo + " e " + maximo);
          return undefined;
        }
        if (v > maximo) {
          avisar(c, (inteiro ? "numero inteiro entre "
            : "numero entre ") + minimo + " e " + maximo +
            " (cortado no teto " + maximo + ", igual ao motor)");
          return maximo;
        }
        return v;
      };
    }
    function minutosBloco(c, v) {
      if (!Array.isArray(v)) {
        avisar(c, "lista como [0, 30]");
        return undefined;
      }
      var temValido = v.slice(0, TETOS.minutosListaMax)
        .some(function (m) {
          return typeof m === "number" && isFinite(m) &&
            Math.floor(m) === m && m >= 0 && m <= 59;
        });
      if (v.length && !temValido) {
        avisar(c, "lista de minutos de 0 a 59");
        return undefined;
      }
      return campoMinutos(c, v, [0], avisar, 0);
    }
    campoBloco("vinhetaACada",
      numeroBloco(0, TETOS.vinhetaACadaMax, true));
    campoBloco("comerciaisMinutos", minutosBloco);
    campoBloco("comerciaisPorIntervalo",
      numeroBloco(1, TETOS.comerciaisPorIntervaloMax, true));
    campoBloco("janelaComercialSegundos",
      numeroBloco(0, TETOS.janelaSegundosMax, true));
    campoBloco("horaCertaJanelaSegundos",
      numeroBloco(0, TETOS.janelaSegundosMax, true));
    campoBloco("comerciais", boolBloco);
    campoBloco("horaCerta", boolBloco);
    campoBloco("horaCertaModo",
      enumBloco(["aguardar", "cortar"]));
    campoBloco("sinal", boolBloco);
    campoBloco("sinalMinutos", minutosBloco);
    campoBloco("sinalQuantidade",
      numeroBloco(0, TETOS.quantidadeSinalHoraMax, true));
    campoBloco("sinalModo", enumBloco(["aguardar", "cortar"]));
    campoBloco("sinalJanelaSegundos",
      numeroBloco(0, TETOS.janelaSegundosMax, true));
    campoBloco("horaCertaMinutos", minutosBloco);
    campoBloco("horaCertaQuantidade",
      numeroBloco(0, TETOS.quantidadeSinalHoraMax, true));
    campoBloco("sinalHoraOrdem",
      enumBloco(["sinal-hora", "hora-sinal"]));
    campoBloco("supressaoSinalHoraMinutos",
      numeroBloco(0, TETOS.supressaoSinalHoraMinutosMax, true));
    campoBloco("comerciaisModo", enumBloco(["aguardar", "cortar"]));
    campoBloco("vinhetaPasta", function (c, v) {
      if (typeof v !== "string") {
        avisar(c, "nome da pasta em texto");
        return undefined;
      }
      if (v.length > TETOS.vinhetaPastaMaxCaracteres) {
        avisar(c, "nome da pasta em texto (ate " +
          TETOS.vinhetaPastaMaxCaracteres +
          " caracteres; cortado no teto, igual ao motor)");
        return cortarTexto(v, TETOS.vinhetaPastaMaxCaracteres);
      }
      return v;
    });
    campoBloco("espacamentoInsercaoVinhetaMusicas",
      numeroBloco(0, TETOS.espacamentoInsercaoVinhetaMax, true));
    campoBloco("repeticaoMinimaMusicaMinutos",
      numeroBloco(0, TETOS.repeticaoMinimaMinutosMax, true));
    campoBloco("repeticaoMinimaArtistaMinutos",
      numeroBloco(0, TETOS.repeticaoMinimaMinutosMax, true));
    campoBloco("pastasNovasNaRotacao", boolBloco);
    return saida;
  }
  function normalizarConfig(brutoOriginal) {
    var bruto = sanitizarDocumento(brutoOriginal, SPEC_CONFIG, "config");
    var config = {};
    copiarCampos(config, bruto);
    config.nome = campoTexto("config.nome", bruto.nome, "Sua Radio");
    config.slogan = campoTexto("config.slogan", bruto.slogan, "");
    config.mostrarNomeSlogan = campoBooleano(
      "config.mostrarNomeSlogan", bruto.mostrarNomeSlogan, false);
    config.autoplay = campoBooleano("config.autoplay", bruto.autoplay, false);
    /* volume/slides sem corte (v3.2.2, tabela canonica):
     * fora da faixa = invalido, vale o padrao, igual ao
     * motor/Resumo (antes o app cortava no teto). */
    config.volumePadrao = campoNumero(
      "config.volumePadrao", bruto.volumePadrao, 0.9, 0, 1,
      null, false, true);
    config.slidesSegundos = campoNumero(
      "config.slidesSegundos", bruto.slidesSegundos, 8, 1, 3600,
      null, true, true);
    var coresBrutas = campoObjeto("config.cores", bruto.cores);
    config.cores = {};
    ["fundo", "fundoCartao", "texto", "textoSuave", "destaque",
     "destaqueTexto", "borda"].forEach(function (chave) {
      if (coresBrutas[chave] === undefined) return;
      var cor = campoTexto(
        "config.cores." + chave, coresBrutas[chave], "");
      /* Cor invalida nao aplica nem vai p/ theme-color:
       * avisa nomeando e vale o CSS/meta do index. */
      if (cor && !corValida(cor)) {
        avisarConfig("config.cores." + chave,
          "cor CSS valida (#rrggbb, rgb(), hsl() ou nome)");
        return;
      }
      if (cor) config.cores[chave] = cor;
    });
    /* Redes livres (v3.2.1): qualquer chave, na ordem e
     * caixa escritas (conhecidas mantem rotulo no
     * render). Teto declarado de 50 botoes: acima corta
     * nomeando. Valor nao-texto avisa nomeando e nao
     * vira botao. */
    var redesBrutas = campoObjeto("config.redes", bruto.redes);
    config.redes = {};
    var chavesRedes = Object.keys(redesBrutas);
    if (chavesRedes.length > 50) {
      avisarConfig("config.redes",
        "ate 50 redes (valem as primeiras 50 na ordem " +
        "escrita, resto ignorado)");
    }
    chavesRedes.slice(0, 50).forEach(function (chave) {
      var valorRede = campoTexto(
        "config.redes." + chave, redesBrutas[chave], "");
      Object.defineProperty(config.redes, chave, {
        value: valorRede, enumerable: true,
        writable: true, configurable: true
      });
    });
    config.fusoRadio = campoTexto("config.fusoRadio",
      bruto.fusoRadio, "America/Fortaleza");
    config.vinhetaACada = campoNumero(
      "config.vinhetaACada", bruto.vinhetaACada, 3, 0, 999,
      null, true);
    config.comerciaisMinutos = campoMinutos(
      "config.comerciaisMinutos", bruto.comerciaisMinutos, [15, 30, 45]);
    config.comerciaisPorIntervalo = campoNumero(
      "config.comerciaisPorIntervalo", bruto.comerciaisPorIntervalo,
      2, 1, 99, null, true);
    config.janelaComercialSegundos = campoNumero(
      "config.janelaComercialSegundos",
      bruto.janelaComercialSegundos, 300, 0, 86400, null, true);
    config.horaCerta = campoBooleano("config.horaCerta", bruto.horaCerta, true);
    if (bruto.horaCertaModo !== undefined &&
        bruto.horaCertaModo !== "aguardar" && bruto.horaCertaModo !== "cortar") {
      avisarConfig("config.horaCertaModo", '"aguardar" ou "cortar"');
      config.horaCertaModo = "aguardar";
    } else {
      config.horaCertaModo = bruto.horaCertaModo || "aguardar";
    }
    config.horaCertaJanelaSegundos = campoNumero(
      "config.horaCertaJanelaSegundos",
      bruto.horaCertaJanelaSegundos, 180, 0, 86400, null, true);
    /* v3.2.0 global: sinal ausente segue o legado
     * horaCerta (false desliga sinal+hora; modo/janela
     * da hora valem para o sinal), igual ao motor. */
    config.comerciais = campoBooleano(
      "config.comerciais", bruto.comerciais, true);
    config.comerciaisModo = campoEnum("config.comerciaisModo",
      bruto.comerciaisModo, ["aguardar", "cortar"], "aguardar");
    config.sinal = campoBooleano(
      "config.sinal", bruto.sinal, config.horaCerta);
    config.sinalMinutos = campoMinutos(
      "config.sinalMinutos", bruto.sinalMinutos, [0], null, 0);
    config.sinalQuantidade = campoNumeroLimitado(
      "config.sinalQuantidade", bruto.sinalQuantidade, 1, 0,
      TETOS.quantidadeSinalHoraMax, true);
    config.sinalModo = campoEnum("config.sinalModo",
      bruto.sinalModo, ["aguardar", "cortar"], config.horaCertaModo);
    config.sinalJanelaSegundos = campoNumeroLimitado(
      "config.sinalJanelaSegundos", bruto.sinalJanelaSegundos,
      config.horaCertaJanelaSegundos, 0, TETOS.janelaSegundosMax,
      true);
    config.horaCertaMinutos = campoMinutos(
      "config.horaCertaMinutos", bruto.horaCertaMinutos, [0], null, 0);
    config.horaCertaQuantidade = campoNumeroLimitado(
      "config.horaCertaQuantidade", bruto.horaCertaQuantidade, 1, 0,
      TETOS.quantidadeSinalHoraMax, true);
    config.sinalHoraOrdem = campoEnum("config.sinalHoraOrdem",
      bruto.sinalHoraOrdem, ["sinal-hora", "hora-sinal"],
      "sinal-hora");
    config.supressaoSinalHoraMinutos = campoNumeroLimitado(
      "config.supressaoSinalHoraMinutos",
      bruto.supressaoSinalHoraMinutos, 10, 0,
      TETOS.supressaoSinalHoraMinutosMax, true);
    if (typeof bruto.vinhetaPasta === "string") {
      config.vinhetaPasta = campoTexto(
        "config.vinhetaPasta", bruto.vinhetaPasta, "");
      if (config.vinhetaPasta.length >
          TETOS.vinhetaPastaMaxCaracteres) {
        avisarConfig("config.vinhetaPasta",
          "nome da pasta em texto (ate " +
          TETOS.vinhetaPastaMaxCaracteres +
          " caracteres; cortado no teto, igual ao motor)");
        config.vinhetaPasta = cortarTexto(config.vinhetaPasta,
          TETOS.vinhetaPastaMaxCaracteres);
      }
    } else {
      if (bruto.vinhetaPasta !== undefined) {
        avisarConfig("config.vinhetaPasta",
          "nome da pasta em texto");
      }
      config.vinhetaPasta = "";
    }
    config.espacamentoInsercaoVinhetaMusicas = campoNumeroLimitado(
      "config.espacamentoInsercaoVinhetaMusicas",
      bruto.espacamentoInsercaoVinhetaMusicas, 1, 0,
      TETOS.espacamentoInsercaoVinhetaMax, true);
    config.repeticaoMinimaMusicaMinutos = campoNumeroLimitado(
      "config.repeticaoMinimaMusicaMinutos",
      bruto.repeticaoMinimaMusicaMinutos, 0, 0,
      TETOS.repeticaoMinimaMinutosMax, true);
    config.repeticaoMinimaArtistaMinutos = campoNumeroLimitado(
      "config.repeticaoMinimaArtistaMinutos",
      bruto.repeticaoMinimaArtistaMinutos, 0, 0,
      TETOS.repeticaoMinimaMinutosMax, true);
    config.pastasNovasNaRotacao = campoBooleano(
      "config.pastasNovasNaRotacao", bruto.pastasNovasNaRotacao,
      false);
    if (!Array.isArray(bruto.blocos) || !bruto.blocos.length) {
      if (bruto.blocos !== undefined) avisarConfig("config.blocos", "lista de blocos");
      config.blocos = BLOCOS_PADRAO_APP;
    } else {
      config.blocos = [];
      if (bruto.blocos.length > BLOCOS_MAX) {
        avisarConfig("config.blocos",
          "lista de ate " + BLOCOS_MAX + " blocos (" +
          bruto.blocos.length + " no config; valem os primeiros " +
          BLOCOS_MAX + ", o resto e ignorado igual ao motor/Resumo)");
      }
      var agregadorBlocos = criarAgregadorAvisos();
      bruto.blocos.slice(0, BLOCOS_MAX).forEach(function (bloco, i) {
        if (!objetoSimples(bloco)) {
          if (!camposDadosAvisados["config.blocos[" + i + "]"]) {
            agregadorBlocos.registrar("config.blocos[" + i + "]",
              "objeto { ... }");
          }
          return;
        }
        config.blocos.push(normalizarBloco(bloco, i, agregadorBlocos));
      });
      agregadorBlocos.finalizar("config.blocos",
        "avisos de bloco invalido agregados");
      if (!config.blocos.length) config.blocos = BLOCOS_PADRAO_APP;
    }
    /* Insercoes automaticas: regra invalida ignorada nomeando. */
    config.insercoesAutomaticas = [];
    if (bruto.insercoesAutomaticas !== undefined) {
      if (!Array.isArray(bruto.insercoesAutomaticas)) {
        avisarConfig("config.insercoesAutomaticas",
          "lista de regras com pasta e aCadaMusicas");
      } else {
        var proibidas = ["backups", ".git", "icons", "logo",
                         "slides", "hora-certa"];
        if (bruto.insercoesAutomaticas.length > INSERCOES_MAX) {
          avisarConfig("config.insercoesAutomaticas",
            "lista de ate " + INSERCOES_MAX + " regras (" +
            bruto.insercoesAutomaticas.length + " no config; valem " +
            "as primeiras " + INSERCOES_MAX +
            ", o resto e ignorado igual ao motor/Resumo)");
        }
        var agregadorRegras = criarAgregadorAvisos();
        bruto.insercoesAutomaticas.slice(0, INSERCOES_MAX)
          .forEach(function (regra, i) {
          var campo = "config.insercoesAutomaticas[" + i + "]";
          if (!objetoSimples(regra)) {
            if (!camposDadosAvisados[campo]) {
              agregadorRegras.registrar(campo,
                "objeto com pasta e aCadaMusicas");
            }
            return;
          }
          if (typeof regra.pasta !== "string" || !regra.pasta.trim()) {
            if (!camposDadosAvisados[campo + ".pasta"]) {
              agregadorRegras.registrar(campo + ".pasta",
                "nome da pasta em texto");
            }
            return;
          }
          var topo = regra.pasta.trim().replace(/\\/g, "/")
            .split("/").filter(function (p) {
              return p !== "" && p !== ".";
            })[0];
          topo = (topo || "").toLowerCase();
          if (proibidas.indexOf(topo) >= 0) {
            agregadorRegras.registrar(campo + ".pasta",
              "pasta fora de backups/.git/icons/logo/slides/hora-certa");
            return;
          }
          if (typeof regra.aCadaMusicas !== "number" ||
              !isFinite(regra.aCadaMusicas) ||
              Math.floor(regra.aCadaMusicas) !== regra.aCadaMusicas ||
              regra.aCadaMusicas < 1) {
            /* Fracao (2.9) NAO vira 2 em silencio: regra ignorada
             * com aviso. Inteiro >= 1, sem teto. */
            if (!camposDadosAvisados[campo + ".aCadaMusicas"]) {
              agregadorRegras.registrar(campo + ".aCadaMusicas",
                "numero inteiro >= 1");
            }
            return;
          }
          /* Duplicada (inclusive alias gospel = musicas/gospel) e
           * detectada depois, com grade+motor, canonizando igual
           * ao motor e ao Resumo (v3.0.2). Guarda o indice original
           * para o aviso nomear a regra certa. */
          config.insercoesAutomaticas.push({
            pasta: regra.pasta,
            aCadaMusicas: regra.aCadaMusicas,
            _indice: i
          });
          });
        agregadorRegras.finalizar("config.insercoesAutomaticas",
          "avisos de regra de insercao invalida agregados");
      }
    }
    if (bruto.eventos !== undefined && !Array.isArray(bruto.eventos)) {
      avisarConfig("config.eventos", "lista de eventos");
      delete config.eventos;
    }
    return config;
  }
  function normalizarGrade(brutoOriginal) {
    var bruto = sanitizarDocumento(brutoOriginal, SPEC_GRADE, "grade");
    var grade = {};
    copiarCampos(grade, bruto);
    if (bruto.slides === undefined) {
      grade.slides = [];
    } else if (!Array.isArray(bruto.slides)) {
      avisarConfig("grade.slides", "lista de slides");
      grade.slides = [];
    } else {
      var invalidos = false;
      var slidesSurrogate = 0, exemplosSurrogate = [];
      grade.slides = bruto.slides.filter(function (slide) {
        var valido = objetoSimples(slide) &&
          typeof slide.arquivo === "string" && !!slide.arquivo;
        if (!valido) invalidos = true;
        return valido;
      }).map(function (slide, i) {
        var titulo = typeof slide.titulo === "string"
          ? cortarTexto(slide.titulo, 500) : "";
        var limpo = limparSurrogate(titulo);
        if (limpo !== null) {
          slidesSurrogate += 1;
          if (exemplosSurrogate.length < 3) {
            exemplosSurrogate.push("grade.slides[" + i + "].titulo");
          }
          titulo = limpo;
        }
        return { arquivo: slide.arquivo, titulo: titulo };
      });
      if (invalidos) avisarConfig("grade.slides", "lista de {arquivo, titulo}");
      if (slidesSurrogate) {
        avisarTextoLivre("titulo de slide (alt) com surrogate " +
          "solto trocado por U+FFFD: total de " + slidesSurrogate +
          " slide(s) (" + exemplosSurrogate.join(", ") +
          (slidesSurrogate > exemplosSurrogate.length
            ? ", e mais " + (slidesSurrogate - exemplosSurrogate.length)
            : "") + "); confira os titulos na grade.");
      }
    }
    return grade;
  }

  var config = normalizarConfig(lerGlobalSeguro("RADIO_CONFIG", "config"));
  var grade = normalizarGrade(lerGlobalSeguro("RADIO_GRADE", "grade"));
  /* Eventos programados (programacao.js, aba Programacao da ferramenta) */
  if (!Array.isArray(config.eventos)) {
    var programacaoBruta = lerGlobalSeguro(
      "RADIO_PROGRAMACAO", "programacao");
    var programacao = (programacaoBruta === undefined)
      ? undefined
      : sanitizarDocumento(programacaoBruta, SPEC_PROGRAMACAO,
          "programacao");
    if (programacao && Array.isArray(programacao.eventos)) {
      config.eventos = programacao.eventos;
    } else {
      if (programacaoBruta !== undefined &&
          !camposDadosAvisados["programacao.eventos"] &&
          !camposDadosAvisados["programacao"]) {
        avisarConfig("programacao.eventos", "lista de eventos");
      }
      config.eventos = [];
    }
  }
  /* Teto agregado no inicio (v3.1.3; inativos fora do teto
   * na v3.1.5), antes de montar a linha: valem os primeiros
   * EVENTOS_MAX eventos ATIVOS POR DIA DA SEMANA (ativo
   * !== false e horario valido; evento de varios dias conta
   * em cada dia dele) e PASSOS_TOTAL_MAX passos ativos por
   * dia, com no maximo PASSOS_MAX_POR_EVENTO por evento
   * (tambem no inativo retido, ate EVENTOS_MAX inativos
   * retidos). Inativo/invalido/dia errado nao consome teto
   * de evento nem de passos do dia:
   * ativo depois de inativos continua valendo. Omitido
   * nomeado no UM aviso agregado e so ativo/passo ativo
   * (o sanitizador ja nomeou ativo omitido na leitura; aqui
   * nomeia o que sobrou, ex.: passos ativos alem do total).
   * Nome de evento cortado em 200 (nao fica gigante retido)
   * e surrogate solto vira U+FFFD com aviso agregado
   * nomeando o campo pelo indice original (_indice).
   * Programacao normal nao muda nem avisa. */
  (function limitarEventosInicio() {
    if (!Array.isArray(config.eventos)) config.eventos = [];
    var eventosOmitidos = 0, passosOmitidos = 0;
    var passosRestantesPorDia = [PASSOS_TOTAL_MAX, PASSOS_TOTAL_MAX,
      PASSOS_TOTAL_MAX, PASSOS_TOTAL_MAX, PASSOS_TOTAL_MAX,
      PASSOS_TOTAL_MAX, PASSOS_TOTAL_MAX];
    var ativosPorDia = [0, 0, 0, 0, 0, 0, 0];
    var inativosRetidos = 0;
    var nomesSurrogate = 0, exemplosNome = [];
    var mantidos = [];
    config.eventos.forEach(function (ev, i) {
      var objeto = !!ev && typeof ev === "object" &&
        !Array.isArray(ev);
      var ativo = objeto && ev.ativo !== false &&
        typeof ev.horario === "string" && ev.horario.length <= 32 &&
        horarioValido(ev.horario, false);
      var mascara = 0;
      if (ativo) {
        if (Array.isArray(ev.dias)) {
          ev.dias.forEach(function (dia) {
            if (typeof dia === "number" && dia >= 0 && dia <= 6 &&
                Math.floor(dia) === dia) mascara |= 1 << dia;
          });
        }
        if (!mascara) mascara = 127;
      }
      if (ativo && mascaraQuotaCheia(mascara, ativosPorDia,
          EVENTOS_MAX)) {
        eventosOmitidos += 1;
        if (Array.isArray(ev.passos)) {
          passosOmitidos += Math.min(ev.passos.length,
            PASSOS_MAX_POR_EVENTO);
        }
        return;
      }
      if (!ativo && inativosRetidos >= EVENTOS_MAX) return;
      if (ativo) mascaraRegistrar(mascara, ativosPorDia, 1);
      else inativosRetidos += 1;
      mantidos.push(ev);
      if (!objeto) return;
      if (typeof ev.nome === "string") {
        var cortado = cortarTexto(ev.nome, 200);
        var limpo = limparSurrogate(cortado);
        if (limpo !== null) {
          nomesSurrogate += 1;
          if (exemplosNome.length < 3) {
            var indice = typeof ev._indice === "number"
              ? ev._indice : i;
            exemplosNome.push("eventos[" + indice + "].nome");
          }
          ev.nome = limpo;
        } else {
          ev.nome = cortado;
        }
      }
      if (!Array.isArray(ev.passos)) return;
      if (!ativo) {
        if (ev.passos.length > PASSOS_MAX_POR_EVENTO) {
          ev.passos = ev.passos.slice(0, PASSOS_MAX_POR_EVENTO);
        }
        return;
      }
      var teto = PASSOS_MAX_POR_EVENTO;
      for (var dia = 0; dia < 7; dia++) {
        if (mascara & (1 << dia)) {
          teto = Math.min(teto, passosRestantesPorDia[dia]);
        }
      }
      if (ev.passos.length > teto) {
        passosOmitidos += ev.passos.length - teto;
        ev.passos = ev.passos.slice(0, Math.max(0, teto));
      }
      mascaraRegistrar(mascara, passosRestantesPorDia,
        -ev.passos.length);
    });
    config.eventos = mantidos;
    if (eventosOmitidos || passosOmitidos) {
      avisarTextoLivre("programacao acima do teto agregado: " +
        eventosOmitidos + " evento(s) ativo(s) omitido(s) alem de " +
        EVENTOS_MAX + " ativos por dia e " + passosOmitidos +
        " passo(s) omitido(s) (maximo " + PASSOS_MAX_POR_EVENTO +
        " por evento e " + PASSOS_TOTAL_MAX +
        " passos ativos por dia no total; inativo/dia errado " +
        "nao consomem o teto do dia); valem os primeiros " +
        "ativos de cada dia, confira a programacao.");
    }
    if (nomesSurrogate) {
      avisarTextoLivre("nome de evento com surrogate solto " +
        "trocado por U+FFFD: total de " + nomesSurrogate +
        " evento(s) (" + exemplosNome.join(", ") +
        (nomesSurrogate > exemplosNome.length
          ? ", e mais " + (nomesSurrogate - exemplosNome.length)
          : "") + "); confira os nomes na programacao.");
    }
  })();
  var motor = window.RADIO_MOTOR;
  /* Insercoes: duplicada por alias, pasta vazia/inexistente e
   * cadencia aCadaMusicas=1 avisam no console nomeando a regra
   * pelo indice ORIGINAL do config (v3.0.2). Canonizacao igual
   * ao motor (resolverPasta) e ao Resumo da ferramenta: alias
   * "gospel" e "musicas/gospel" sao a mesma regra. */
  if (motor && motor.poolPasta) {
    /* Indice de pastas da grade construido UMA vez (v3.0.9):
     * validar regra chamando motor.resolverPasta/poolPasta por
     * regra resanitizava a grade inteira e varria todas as
     * chaves a cada regra (quadratico: 1.000 regras travava).
     * O indice espelha resolverPasta do motor: acerto exato
     * primeiro, depois primeira chave da mesma minuscula;
     * pool so conta item valido (arquivo + duracao > 0). */
    /* Cache por identidade da lista: pool grande compartilhado
     * entre pastas/periodos nao e recontado por chave. */
    var cacheTamanhoPool =
      (typeof WeakMap === "function") ? new WeakMap() : null;
    function tamanhoPoolValido(lista) {
      if (!Array.isArray(lista)) return 0;
      if (cacheTamanhoPool && cacheTamanhoPool.has(lista)) {
        return cacheTamanhoPool.get(lista);
      }
      var total = 0;
      for (var q = 0; q < lista.length; q++) {
        var it = lista[q];
        if (it && typeof it.arquivo === "string" && it.arquivo &&
            isFinite(it.duracao) && it.duracao > 0) total += 1;
      }
      if (cacheTamanhoPool) cacheTamanhoPool.set(lista, total);
      return total;
    }
    function indiceMapa(mapa) {
      var exato = Object.create(null);
      var baixa = Object.create(null);
      if (mapa && typeof mapa === "object" && !Array.isArray(mapa)) {
        Object.keys(mapa).forEach(function (k) {
          var entrada = { chave: k,
                          pool: tamanhoPoolValido(mapa[k]) };
          exato[k] = entrada;
          var kb = k.toLowerCase();
          if (!(kb in baixa)) baixa[kb] = entrada;
        });
      }
      return { exato: exato, baixa: baixa };
    }
    var indicePastas = indiceMapa(grade.pastas);
    var indiceMusicas = indiceMapa(grade.musicas);
    var poolVinhetasGrade = tamanhoPoolValido(grade.vinhetas);
    var poolComerciaisGrade = tamanhoPoolValido(grade.comerciais);
    var TOPOS_PROIBIDOS_APP = ["backups", ".git", "icons", "logo",
                               "slides", "hora-certa"];
    function buscarIndice(indice, chave) {
      if (chave in indice.exato) return indice.exato[chave];
      var kb = chave.toLowerCase();
      return (kb in indice.baixa) ? indice.baixa[kb] : null;
    }
    function resolverPastaLocal(pasta) {
      var p = motor.normalizarPasta(pasta);
      if (!p) return { canonica: "", pool: 0 };
      var pMin = p.toLowerCase();
      if (TOPOS_PROIBIDOS_APP.indexOf(pMin.split("/")[0]) >= 0) {
        return { canonica: pMin, pool: 0 };
      }
      var achada = buscarIndice(indicePastas, p);
      if (achada && achada.pool > 0) {
        return { canonica: achada.chave.toLowerCase(),
                 pool: achada.pool };
      }
      if (pMin === "vinhetas") {
        return { canonica: "vinhetas", pool: poolVinhetasGrade };
      }
      if (pMin === "comerciais") {
        return { canonica: "comerciais", pool: poolComerciaisGrade };
      }
      if (pMin.indexOf("musicas/") === 0 &&
          p.indexOf("/", "musicas/".length) < 0) {
        var nomeMus = p.slice("musicas/".length);
        var achadaMus = buscarIndice(indiceMusicas, nomeMus);
        if (achadaMus) {
          return { canonica: "musicas/" +
                     achadaMus.chave.toLowerCase(),
                   pool: achadaMus.pool };
        }
        return { canonica: pMin, pool: 0 };
      }
      if (p.indexOf("/") < 0) {
        achada = buscarIndice(indicePastas, "musicas/" + p);
        if (achada && achada.pool > 0) {
          return { canonica: achada.chave.toLowerCase(),
                   pool: achada.pool };
        }
        achadaMus = buscarIndice(indiceMusicas, p);
        if (achadaMus) {
          return { canonica: "musicas/" +
                     achadaMus.chave.toLowerCase(),
                   pool: achadaMus.pool };
        }
      }
      return { canonica: pMin, pool: 0 };
    }
    var agregadorDuplicadas = criarAgregadorAvisos(true);
    var agregadorVazias = criarAgregadorAvisos(true);
    var insercoesVistas = Object.create(null);
    var insercoesValidas = [];
    var canonicasValidas = [];
    (config.insercoesAutomaticas || []).forEach(function (regra) {
      var i = (typeof regra._indice === "number") ? regra._indice : "?";
      var resolvido = resolverPastaLocal(regra.pasta);
      var canonica = resolvido.canonica;
      /* Pasta de um segmento sem pool na raiz e alias de
       * musicas/<pasta> mesmo vazia: duplicada continua duplicada. */
      if (canonica.indexOf("/") < 0 &&
          canonica !== "vinhetas" && canonica !== "comerciais" &&
          !(canonica in indicePastas.baixa)) {
        canonica = "musicas/" + canonica;
      }
      if (canonica in insercoesVistas) {
        agregadorDuplicadas.registrar(
          "config.insercoesAutomaticas[" + i + "].pasta",
          "pasta sem duplicar regra de insercao (" +
          cortarTexto(regra.pasta, 80) +
          " e a mesma pasta de " +
          cortarTexto(insercoesVistas[canonica], 80) +
          "; a primeira vale)");
        return;
      }
      insercoesVistas[canonica] = regra.pasta;
      if (!resolvido.pool) {
        agregadorVazias.registrar(
          "config.insercoesAutomaticas[" + i + "].pasta",
          "pasta com MP3 na grade (" + cortarTexto(regra.pasta, 80) +
          " vazia ou inexistente; insercao pulada)");
        return;
      }
      insercoesValidas.push(regra);
      canonicasValidas.push(canonica);
    });
    config.insercoesAutomaticas = insercoesValidas;
    /* vinhetaPasta escolhida vazia/inexistente: vinheta
     * automatica nao toca (motor nao cai para a padrao
     * em silencio) - avisa nomeando, global e por bloco.
     * Insercao na mesma pasta duplica a rotacao. */
    (function () {
      var canonicaVinheta = "";
      if (config.vinhetaPasta) {
        var resolvidaVinheta = resolverPastaLocal(config.vinhetaPasta);
        canonicaVinheta = resolvidaVinheta.canonica;
        if (!resolvidaVinheta.pool) {
          avisarConfig("config.vinhetaPasta",
            "pasta com MP3 na grade (" +
            cortarTexto(config.vinhetaPasta, 80) +
            " vazia ou inexistente; vinheta automatica nao toca)");
        }
      }
      (config.blocos || []).forEach(function (bloco, i) {
        if (bloco.vinhetaPasta &&
            !resolverPastaLocal(bloco.vinhetaPasta).pool) {
          avisarConfig("config.blocos[" + i + "].vinhetaPasta",
            "pasta com MP3 na grade (" +
            cortarTexto(bloco.vinhetaPasta, 80) +
            " vazia ou inexistente; vinheta automatica nao " +
            "toca nesse bloco)");
        }
      });
      if (canonicaVinheta) {
        canonicasValidas.forEach(function (canonica, idx) {
          if (canonica === canonicaVinheta) {
            avisarConfig("config.insercoesAutomaticas[" +
              insercoesValidas[idx]._indice + "].pasta",
              "insercao na mesma pasta da vinhetaPasta (" +
              cortarTexto(config.vinhetaPasta, 80) +
              ") duplica a rotacao automatica da vinheta");
          }
        });
      }
    })();
    agregadorDuplicadas.finalizar("config.insercoesAutomaticas",
      "avisos de regra de insercao duplicada agregados");
    agregadorVazias.finalizar("config.insercoesAutomaticas",
      "avisos de regra de insercao vazia/inexistente agregados");
    /* aCada=1 avisa SEMPRE, mesmo sozinha sem vinheta (v3.0.4). */
    var agregadorACada1 = criarAgregadorAvisos(true);
    insercoesValidas.forEach(function (regra) {
      if (regra.aCadaMusicas !== 1) return;
      agregadorACada1.registrar(
        "config.insercoesAutomaticas[" + regra._indice +
        "].aCadaMusicas",
        "cadencia a cada 1 musica e intensa: a alternancia " +
        "justa com credito de atraso garante vez as outras " +
        "insercoes e a vinheta, mas confira se e isso mesmo");
    });
    agregadorACada1.finalizar("config.insercoesAutomaticas",
      "avisos de cadencia a cada 1 musica agregados");
    /* Duplicacao com automatica, pai+filho e saturacao (v3.0.4):
     * avisa nomeando, sem desligar a regra. Pai+filho por trie
     * de segmentos com CONTAGEM de descendentes por no: total
     * de pares exato sem enumerar pares (400 regras aninhadas
     * = 79.801 pares, nao 79.801 avisos). Primeiros 20 pares
     * detalhados + 1 resumo com total e omitidos. */
    var LIMITE_AVISOS_PAI_FILHO = 20;
    var totalParesPaiFilho = 0;
    var avisosPaiFilho = 0;
    var linhasPaiFilho = []; /* adiadas p/ depois da saturacao */
    function novoNoTrie() {
      return { filhos: Object.create(null), regra: -1,
               descendentes: 0, primeiroDescendente: -1 };
    }
    var raizTrie = novoNoTrie();
    var agregadorDuplicaAuto = criarAgregadorAvisos(true);
    insercoesValidas.forEach(function (regra, idx) {
      var canonica = canonicasValidas[idx];
      if (canonica === "vinhetas/padrao" || canonica === "vinhetas" ||
          canonica === "comerciais" ||
          canonica.indexOf("comerciais/") === 0) {
        agregadorDuplicaAuto.registrar(
          "config.insercoesAutomaticas[" + regra._indice + "].pasta",
          "insercao em " + cortarTexto(regra.pasta, 80) +
          " duplica a rotacao " +
          "automatica da mesma pasta (vinheta padrao/comercial): " +
          "o mesmo arquivo pode voltar pela insercao; confira");
      }
      var partes = canonica.split("/");
      var no = raizTrie;
      var ancestrais = [];
      var caminho = [raizTrie];
      for (var q = 0; q < partes.length; q++) {
        if (!(partes[q] in no.filhos)) {
          no.filhos[partes[q]] = novoNoTrie();
        }
        no = no.filhos[partes[q]];
        caminho.push(no);
        if (q < partes.length - 1 && no.regra >= 0) {
          ancestrais.push(no.regra);
        }
      }
      /* Pares novos desta regra: ancestrais ja vistos (um por
       * prefixo, duplicada ja saiu) + descendentes ja vistos
       * contados no no (sem listar). */
      var paresNovos = ancestrais.length + no.descendentes;
      totalParesPaiFilho += paresNovos;
      function avisarPar(j) {
        if (avisosPaiFilho >= LIMITE_AVISOS_PAI_FILHO) return;
        avisosPaiFilho += 1;
        linhasPaiFilho.push([
          "config.insercoesAutomaticas[" + regra._indice + "].pasta",
          "insercoes pai+filho (" +
          cortarTexto(insercoesValidas[j].pasta, 80) + " e " +
          cortarTexto(regra.pasta, 80) + "): as pastas se " +
          "sobrepoem e o mesmo arquivo pode tocar pelas duas regras"]);
      }
      ancestrais.forEach(avisarPar);
      if (no.descendentes > 0 && no.primeiroDescendente >= 0) {
        avisarPar(no.primeiroDescendente);
      }
      if (no.regra < 0) no.regra = idx;
      for (var r = 1; r < caminho.length - 1; r++) {
        caminho[r].descendentes += 1;
        if (caminho[r].primeiroDescendente < 0) {
          caminho[r].primeiroDescendente = idx;
        }
      }
      /* Raiz nao conta; prefixos proprios sao caminho[1..-2]
       * mais o no pai quando a regra e filha direta da raiz
       * nao ha prefixo proprio alem dela mesma. O no final
       * (a propria pasta) recebe descendentes das regras
       * futuras via caminho delas. */
    });
    agregadorDuplicaAuto.finalizar("config.insercoesAutomaticas",
      "avisos de insercao duplicando rotacao automatica agregados");
    if (totalParesPaiFilho > avisosPaiFilho) {
      linhasPaiFilho.push(["config.insercoesAutomaticas",
        "insercoes pai+filho: total de " + totalParesPaiFilho +
        " pares de regras sobrepostas (" +
        (totalParesPaiFilho - avisosPaiFilho) +
        " pares omitidos neste aviso; mostrados os primeiros " +
        avisosPaiFilho + " exemplos acima): as pastas se " +
        "sobrepoem e o mesmo arquivo pode tocar pelas duas regras"]);
    }
    var taxaInsercoes = insercoesValidas.reduce(function (soma, r) {
      return soma + 1 / r.aCadaMusicas;
    }, 0);
    /* Saturacao pelo PIOR bloco aplicavel (v3.0.6), igual ao
     * Resumo: bloco vencedor por dia/minuto manda (primeiro que
     * casa, atravessando a meia-noite); sem bloco no minuto vale
     * o config geral; bloco sombreado nunca aplica. Calculo por
     * cobertura de intervalos com horario pre-parseado (v3.0.9):
     * bloco vence em algum minuto sse o intervalo dele nao esta
     * todo coberto pelos anteriores naquele dia - sem varrer
     * 7 x 1440 minutos x blocos reparseando horario. */
    var piorVinheta = (function () {
      var geral = Math.floor(Number(config.vinhetaACada));
      var aplicaveis = Object.create(null);
      function registrar(aCada, fonte) {
        if (!aplicaveis[aCada]) aplicaveis[aCada] = Object.create(null);
        aplicaveis[aCada][fonte] = true;
      }
      function minutos(hhmm) {
        var p = String(hhmm).split(":");
        return Number(p[0]) * 60 + Number(p[1]);
      }
      var blocosPre = config.blocos.map(function (bloco) {
        var mascara = 0;
        (bloco.dias || []).forEach(function (dia) {
          if (typeof dia === "number" && dia >= 0 && dia <= 6 &&
              Math.floor(dia) === dia) mascara |= 1 << dia;
        });
        if (!mascara) mascara = 127;
        return {
          ini: minutos(bloco.inicio), fim: minutos(bloco.fim),
          diasMascara: mascara, nome: bloco.nome,
          vinhetaACada: bloco.vinhetaACada
        };
      });
      for (var dia = 0; dia < 7; dia++) {
        var ontem = (dia + 6) % 7;
        var cobertos = []; /* intervalos [ini, fim) disjuntos */
        function descoberto(ini, fim) {
          var cursor = ini;
          for (var c = 0; c < cobertos.length; c++) {
            if (cobertos[c][1] <= cursor) continue;
            if (cobertos[c][0] > cursor) return true;
            cursor = Math.max(cursor, cobertos[c][1]);
            if (cursor >= fim) return false;
          }
          return cursor < fim;
        }
        function cobrir(ini, fim) {
          var novos = [], novoIni = ini, novoFim = fim, inserido = false;
          for (var c = 0; c < cobertos.length; c++) {
            var a = cobertos[c][0], b = cobertos[c][1];
            if (b < novoIni) { novos.push(cobertos[c]); }
            else if (a > novoFim) {
              if (!inserido) { novos.push([novoIni, novoFim]); inserido = true; }
              novos.push(cobertos[c]);
            } else {
              novoIni = Math.min(novoIni, a);
              novoFim = Math.max(novoFim, b);
            }
          }
          if (!inserido) novos.push([novoIni, novoFim]);
          cobertos = novos;
        }
        blocosPre.forEach(function (bloco) {
          if (bloco.ini === bloco.fim) return;
          var intervalos = [];
          if (bloco.ini < bloco.fim) {
            if (bloco.diasMascara & (1 << dia)) {
              intervalos.push([bloco.ini, bloco.fim]);
            }
          } else {
            if (bloco.diasMascara & (1 << dia)) {
              intervalos.push([bloco.ini, 1440]);
            }
            if ((bloco.diasMascara & (1 << ontem)) && bloco.fim > 0) {
              intervalos.push([0, bloco.fim]);
            }
          }
          var vence = intervalos.some(function (iv) {
            return descoberto(iv[0], iv[1]);
          });
          if (vence) {
            if (bloco.vinhetaACada === undefined) {
              registrar(geral, "config geral");
            } else {
              registrar(Math.floor(Number(bloco.vinhetaACada)),
                "bloco '" + cortarTexto(String(bloco.nome), 40) + "'");
            }
          }
          intervalos.forEach(function (iv) { cobrir(iv[0], iv[1]); });
        });
        if (descoberto(0, 1440)) registrar(geral, "config geral");
      }
      var positivos = Object.keys(aplicaveis).map(Number)
        .filter(function (a) { return a > 0; });
      if (!positivos.length) return { aCada: 0, fonte: "config geral" };
      var pior = Math.min.apply(null, positivos);
      var fontes = Object.keys(aplicaveis[pior]).sort();
      return { aCada: pior,
               fonte: fontes.slice(0, 5).join(" + ") +
                 (fontes.length > 5
                   ? " + e mais " + (fontes.length - 5) + " fonte(s)"
                   : "") };
    })();
    var taxaVinheta = piorVinheta.aCada > 0
      ? 1 / piorVinheta.aCada : 0;
    if (piorVinheta.aCada === 1) {
      avisarConfig("config.vinhetaACada",
        "vinheta a cada 1 musica no pior bloco aplicavel (" +
        piorVinheta.fonte + ") e cadencia intensa: alterna " +
        "com insercoes pela alternancia justa, mas confira se " +
        "e isso mesmo");
    }
    if (taxaInsercoes + taxaVinheta > 1.000001) {
      avisarConfig("config.insercoesAutomaticas",
        "saturacao: insercoes (" + taxaInsercoes.toFixed(2) +
        "/musica) + vinheta automatica (" +
        taxaVinheta.toFixed(2) + "/musica, pior bloco aplicavel: " +
        piorVinheta.fonte + ", vinheta a cada " +
        piorVinheta.aCada + " musica) passam de 1 por " +
        "musica; o espacamento configurado entre insercao " +
        "e vinheta) reparte as vagas e a taxa real de cada " +
        "regra fica abaixo da nominal");
    }
    /* Saturacao/vinheta intensa ja emitidas acima (prioridade):
     * so agora os outros avisos de insercao, na ordem de antes. */
    agregadorDuplicadas.emitir();
    agregadorVazias.emitir();
    agregadorACada1.emitir();
    agregadorDuplicaAuto.emitir();
    linhasPaiFilho.forEach(function (linha) {
      avisarConfig(linha[0], linha[1]);
    });
  }
  /* Config/grade ja normalizados sao dado simples conhecido:
   * marca para o motor nao resanitizar a cada blocoEm/linha. */
  if (motor && motor.marcarDocumentoConhecido) {
    motor.marcarDocumentoConhecido(config, "config");
    motor.marcarDocumentoConhecido(grade, "grade");
  }
  if ($("versaoApp")) $("versaoApp").textContent = VERSAO_APP;

  /* Caminho de arquivo codificado POR SEGMENTO: "#" "?" "%" espaco e
   * acento no nome viram %23 %3F %25 %20 %C3%A7... sem quebrar as
   * barras do caminho. encodeURI nao codifica # nem ? (o arquivo
   * "louvor #1.mp3" virava pedido de outro caminho e nunca tocava).
   * Surrogate solto no nome (grade/config plantado, ex.:
   * "slides/\ud83d.png") NAO mata o app (v3.1.1):
   * encodeURIComponent lancava URIError na inicializacao
   * (slide) e no play (audio). O surrogate solto vira U+FFFD
   * codificado (%EF%BF%BD) - o arquivo provavelmente nao
   * carrega e cai no pulo/oculta de sempre - com aviso
   * nomeando o arquivo, uma vez por arquivo distinto e com
   * teto (sem repetir a cada slide/play). Caminho valido
   * (inclusive emoji inteiro) codifica igual, byte a byte. */
  var caminhosSurrogateAvisados = Object.create(null);
  var totalCaminhosSurrogateAvisados = 0;
  var resumoSurrogateAvisado = false;
  var LIMITE_AVISOS_SURROGATE = 20;
  function avisarCaminhoSurrogate(caminho) {
    var chave = caminho.length > 500
      ? caminho.slice(0, 500) + "|" + caminho.length : caminho;
    if (caminhosSurrogateAvisados[chave] || resumoSurrogateAvisado) {
      return;
    }
    if (totalCaminhosSurrogateAvisados >= LIMITE_AVISOS_SURROGATE) {
      resumoSurrogateAvisado = true;
      avisarTextoLivre("mais arquivos com surrogate solto no nome " +
        "omitidos alem dos " + LIMITE_AVISOS_SURROGATE +
        " avisos acima; confira os nomes na grade/config.");
      return;
    }
    caminhosSurrogateAvisados[chave] = true;
    totalCaminhosSurrogateAvisados += 1;
    var exibido = "";
    for (var i = 0; i < caminho.length; i++) {
      var codigo = caminho.charCodeAt(i);
      if (codigo >= 0xD800 && codigo <= 0xDFFF) {
        var proximo = i + 1 < caminho.length
          ? caminho.charCodeAt(i + 1) : 0;
        var anterior = i > 0 ? caminho.charCodeAt(i - 1) : 0;
        var parValido = codigo <= 0xDBFF
          ? (proximo >= 0xDC00 && proximo <= 0xDFFF)
          : (anterior >= 0xD800 && anterior <= 0xDBFF);
        exibido += parValido ? caminho[i]
          : "\\u" + codigo.toString(16);
      } else {
        exibido += caminho[i];
      }
    }
    avisarTextoLivre("arquivo com surrogate solto no nome (" +
      cortarTexto(exibido, 200) + "): codificado com U+FFFD; " +
      "confira o nome na grade/config (o arquivo provavelmente " +
      "nao carrega).");
  }
  function codificarCaminho(caminho) {
    var texto = String(caminho);
    var limpo = null;
    for (var i = 0; i < texto.length; i++) {
      var codigo = texto.charCodeAt(i);
      if (codigo >= 0xD800 && codigo <= 0xDBFF) {
        var proximo = i + 1 < texto.length
          ? texto.charCodeAt(i + 1) : 0;
        if (proximo >= 0xDC00 && proximo <= 0xDFFF) {
          if (limpo !== null) limpo += texto[i] + texto[i + 1];
          i += 1;
        } else {
          if (limpo === null) limpo = texto.slice(0, i);
          limpo += "\uFFFD";
        }
      } else if (codigo >= 0xDC00 && codigo <= 0xDFFF) {
        if (limpo === null) limpo = texto.slice(0, i);
        limpo += "\uFFFD";
      } else if (limpo !== null) {
        limpo += texto[i];
      }
    }
    if (limpo !== null) avisarCaminhoSurrogate(texto);
    return (limpo === null ? texto : limpo).split("/")
      .map(function (segmento) {
        return encodeURIComponent(segmento);
      }).join("/");
  }
  var audio = $("audio"), btnPlay = $("btnPlay"), btnPause = $("btnPause");
  var avisoEl = $("aviso"), toqueEl = $("toqueParaOuvir");

  /* ---------- cores/nome/redes vindos do config.js (sem painel no app) ---- */
  var cores = config.cores || {};
  var mapaCores = {
    fundo: "--fundo", fundoCartao: "--fundo-cartao", texto: "--texto",
    textoSuave: "--texto-suave", destaque: "--destaque",
    destaqueTexto: "--destaque-texto", borda: "--borda"
  };
  Object.keys(mapaCores).forEach(function (k) {
    if (cores[k]) document.documentElement.style.setProperty(mapaCores[k], cores[k]);
  });
  /* theme-color sincroniza com cores.fundo (v3.2.1):
   * atualiza TODAS as metas theme-color (inclusive com
   * media), cria se faltar antes do manifest (ordem do
   * head: theme-color antes do manifest, igual ao
   * index entregue) e sincroniza o titulo do app
   * instalado. Cor invalida ja foi recusada nomeando na
   * normalizacao: meta do index continua valendo. O
   * manifest.webmanifest em si e arquivo entregue
   * (name/theme_color dele trocam na troca do exemplo,
   * declarada no config); aqui so a meta da pagina. */
  function sincronizarMeta(nome, conteudo) {
    if (!conteudo || typeof document.querySelectorAll !==
        "function" || !document.head) return;
    var metas = document.querySelectorAll(
      'meta[name="' + nome + '"]');
    if (metas && metas.length) {
      for (var i = 0; i < metas.length; i++) {
        metas[i].setAttribute("content", conteudo);
      }
      return;
    }
    var metaNova = document.createElement("meta");
    metaNova.setAttribute("name", nome);
    metaNova.setAttribute("content", conteudo);
    var manifest = typeof document.querySelector === "function"
      ? document.querySelector('link[rel="manifest"]') : null;
    if (manifest && manifest.parentNode === document.head &&
        typeof document.head.insertBefore === "function") {
      document.head.insertBefore(metaNova, manifest);
    } else if (typeof document.head.appendChild === "function") {
      document.head.appendChild(metaNova);
    }
  }
  if (cores.fundo) sincronizarMeta("theme-color", cores.fundo);
  document.title = config.nome || "Sua Radio";
  sincronizarMeta("apple-mobile-web-app-title",
    config.nome || "Sua Radio");
  sincronizarMeta("application-name", config.nome || "Sua Radio");
  if (config.mostrarNomeSlogan) {
    if (config.nome) { $("nomeRadio").textContent = config.nome; $("nomeRadio").hidden = false; }
    if (config.slogan) { $("sloganRadio").textContent = config.slogan; $("sloganRadio").hidden = false; }
  }
  $("logo").addEventListener("error", function () {
    this.hidden = true;
    if (config.nome) { $("nomeRadio").textContent = config.nome; $("nomeRadio").hidden = false; }
  });

  /* Redes (v3.2.1): qualquer chave do config.redes vira
   * botao, na ordem e caixa escritas; conhecida (caixa
   * nao importa) mantem rotulo conhecido, nova mostra a
   * chave como escrita (texto via textContent, sem
   * HTML). URL so http/https/mailto/tel: javascript:,
   * data: e texto sem esquema sao recusados nomeando
   * config.redes.<chave>, sem botao. Vazio = sem botao,
   * sem aviso. */
  var rotulosRedes = { whatsapp: "WhatsApp", youtube: "YouTube", instagram: "Instagram", facebook: "Facebook", site: "Site" };
  Object.keys(config.redes || {}).forEach(function (chave) {
    var link = String(config.redes[chave] || "").trim();
    if (!link) return;
    var url = null;
    try { url = new URL(link); } catch (e) { url = null; }
    if (!url || ["http:", "https:", "mailto:", "tel:"]
        .indexOf(url.protocol) < 0) {
      avisarConfig("config.redes." + chave,
        "link http/https/mailto/tel (botao nao aparece)");
      return;
    }
    var conhecida = rotulosRedes[chave.trim().toLowerCase()];
    var rotulo = conhecida ||
      cortarTexto(chave.trim(), 80) || chave;
    var a = document.createElement("a");
    a.href = url.href;
    if (url.protocol === "http:" || url.protocol === "https:") {
      a.target = "_blank";
      a.rel = "noopener noreferrer";
    }
    a.textContent = rotulo;
    if (typeof a.setAttribute === "function") {
      a.setAttribute("data-rede",
        conhecida ? chave.trim().toLowerCase() : "nova");
      a.setAttribute("aria-label", rotulo);
    }
    $("redes").appendChild(a);
  });

  /* ---------- slides opcionais (slides/); sem slide, fica so a logo ------- */
  var slides = (grade.slides || []).filter(function (s) { return s && s.arquivo; });
  var slideIdx = 0;
  function mostrarSlide() {
    if (!slides.length) { $("slide").hidden = true; return; }
    var s = slides[slideIdx % slides.length];
    $("slide").src = codificarCaminho(s.arquivo);
    $("slide").alt = textoExibicao(
      "titulo do slide (alt)", s.titulo || "");
    $("slide").hidden = false;
    slideIdx += 1;
  }
  $("slide").addEventListener("error", function () { this.hidden = true; });
  mostrarSlide();
  if (slides.length > 1) {
    setInterval(mostrarSlide, Math.max(3, Number(config.slidesSegundos) || 8) * 1000);
  }

  /* ---------- estado da reproducao sincronizada --------------------------- */
  var desejoTocar = false;
  var arquivoCarregado = "";
  var itemManual = null;      /* desvio apos arquivo faltando: toca o proximo do inicio */
  var indiceManual = -1;
  var arquivosFalhos = Object.create(null);
  var errosSeguidos = 0;
  var geracaoPlay = 0;        /* cada tentativa de tocar tem numero; sinal velho e ignorado */
  var falhaTratadaGeracao = -1;
  var suprimirProximoErro = false; /* error duplicado apos reject ja tratado */
  var ultimaSincronizacao = 0;
  var cacheLinha = { data: "", linha: [] };
  var corteLinhaAvisado = "";
  var diagnosticoRepeticaoAvisado = "";
  var diagnosticoConfigAvisado = "";

  var fusoInvalidoAvisado = "";
  function resultadoAgora() {
    /* Programacao ao vivo sincronizada: data/segundos sao os do
     * fuso fixo da radio (config fusoRadio, padrao
     * America/Fortaleza), nao os do ouvinte - todos ouvem o
     * mesmo item no mesmo ponto, em qualquer lugar. */
    var naRadio = motor.agoraNaRadio(config, new Date());
    if (naRadio.fusoInvalido &&
        fusoInvalidoAvisado !== naRadio.fusoInvalido) {
      fusoInvalidoAvisado = naRadio.fusoInvalido;
      avisarTextoLivre("fusoRadio invalido no config.js (" +
        naRadio.fusoInvalido + "): vale o padrao " +
        motor.FUSO_RADIO_PADRAO + ". Corrija para um fuso IANA " +
        "(ex.: America/Fortaleza, America/Sao_Paulo).");
    }
    var dataISO = naRadio.ano + "-" + naRadio.mes + "-" + naRadio.dia;
    if (cacheLinha.data !== dataISO) {
      cacheLinha = {
        data: dataISO,
        linha: motor.construirLinhaDoTempo(config, grade,
          naRadio.ano, naRadio.mes, naRadio.dia)
      };
      /* Corte agregado da linha/eventos (v3.1.3): um aviso por
       * dia nomeando o omitido, nunca enxurrada nem silencio. */
      var diagnostico = cacheLinha.linha.diagnosticoRepeticao;
      if (diagnostico && (diagnostico.relaxamentos > 0 ||
            (diagnostico.virada &&
             diagnostico.virada.violacoes > 0)) &&
          diagnosticoRepeticaoAvisado !== dataISO) {
        diagnosticoRepeticaoAvisado = dataISO;
        avisarTextoLivre("repeticao minima relaxada " +
          diagnostico.relaxamentos + " vez(es) hoje" +
          (diagnostico.virada &&
              (diagnostico.virada.relaxamentos ||
               diagnostico.virada.violacoes)
            ? " (" + Math.max(diagnostico.virada.relaxamentos,
                diagnostico.virada.violacoes) +
              " na virada do dia)" : "") +
          ": acervo/artistas nao alcancam o intervalo " +
          "pedido (musica " +
          diagnostico.repeticaoMinimaMusicaMinutos +
          " min, artista " +
          diagnostico.repeticaoMinimaArtistaMinutos +
          " min) sem buraco; confira no Resumo/previa.");
      }
      /* Invalidos/cortes nomeados pelo motor (eventos/
       * passos que o app nao normaliza): 1 aviso por dia
       * com os campos, igual ao Resumo. */
      var diagConfig = cacheLinha.linha.diagnosticoConfig;
      if (diagConfig &&
          (diagConfig.totalInvalidos || diagConfig.totalCortes) &&
          diagnosticoConfigAvisado !== dataISO) {
        diagnosticoConfigAvisado = dataISO;
        var camposDiag = diagConfig.invalidos
          .concat(diagConfig.cortes).slice(0, 5)
          .map(function (d) { return d.campo; }).join(", ");
        avisarTextoLivre("config/programacao com " +
          diagConfig.totalInvalidos + " campo(s) invalido(s) e " +
          diagConfig.totalCortes + " corte(s) de teto (" +
          camposDiag + "); vale o padrao/nivel seguinte ou o " +
          "teto, confira no Resumo.");
      }
      var corte = cacheLinha.linha.corteAgregado;
      if (corte && corteLinhaAvisado !== dataISO) {
        corteLinhaAvisado = dataISO;
        avisarTextoLivre("linha do dia com teto agregado: " +
          (corte.linhaCortada
            ? "linha cortada em " + corte.itens + " itens (teto " +
              corte.tetoItens + "); o resto do dia nao entra. "
            : "") +
          (corte.eventosOmitidos || corte.passosOmitidos
            ? corte.eventosOmitidos + " evento(s) e " +
              corte.passosOmitidos +
              " passo(s) omitido(s) pelo teto de eventos/passos. "
            : "") +
          "Confira a programacao/grade (duracoes muito curtas " +
          "ou eventos/passos demais).");
      }
    }
    var r = motor.buscarItem(cacheLinha.linha, naRadio.segundos);
    r.linha = cacheLinha.linha;
    r.agoraRadio = naRadio;
    r.bloco = motor.blocoEm(config, naRadio.ano, naRadio.mes,
      naRadio.dia, naRadio.segundos);
    return r;
  }

  var avisoTimer = null;
  function avisar(texto, temporario) {
    avisoEl.textContent = texto;
    avisoEl.hidden = !texto;
    if (avisoTimer) clearTimeout(avisoTimer);
    if (texto && temporario) {
      avisoTimer = setTimeout(function () { avisoEl.hidden = true; }, 6000);
    }
  }

  /* Titulo/nome exibido (v3.1.3): surrogate solto vira U+FFFD
   * com aviso nomeando o campo, uma vez por texto distinto e
   * com teto (mostrar roda a cada 500 ms, nao repete). */
  var textosSurrogateAvisados = Object.create(null);
  var totalTextosSurrogateAvisados = 0;
  var resumoTextoSurrogateAvisado = false;
  function textoExibicao(campo, texto) {
    var valor = cortarTexto(String(texto || ""), 500);
    var limpo = limparSurrogate(valor);
    if (limpo === null) return valor;
    /* mostrarSlide roda antes destas vars inicializarem; o
     * titulo do slide ja foi avisado/limpo na normalizacao. */
    if (!textosSurrogateAvisados) return limpo;
    /* Mesmo texto como titulo atual e proximo avisa uma vez. */
    var chave = valor.slice(0, 200) + "|" + valor.length;
    if (!textosSurrogateAvisados[chave] &&
        !resumoTextoSurrogateAvisado) {
      if (totalTextosSurrogateAvisados >= 20) {
        resumoTextoSurrogateAvisado = true;
        avisarTextoLivre("mais textos com surrogate solto " +
          "omitidos alem dos 20 avisos acima; confira titulos/" +
          "nomes na grade/programacao.");
      } else {
        textosSurrogateAvisados[chave] = true;
        totalTextosSurrogateAvisados += 1;
        avisarTextoLivre(campo + " com surrogate solto: trocado " +
          "por U+FFFD; confira o texto na grade/programacao.");
      }
    }
    return limpo;
  }

  var rotulosTipo = {
    "musica": "Musica", "vinheta": "Vinheta", "comercial": "Comercial",
    "sinal-hora": "Sinal da hora certa", "hora-certa": "Hora certa",
    "insercao": "Insercao"
  };

  function mostrar() {
    var r = resultadoAgora();
    if (!r.item) {
      $("tituloAtual").textContent = "Grade vazia";
      $("detalheAtual").textContent = "Nenhuma musica na grade. Rode Montar_Programacao.pyw.";
      $("progresso").style.width = "0%";
      avisar("A grade esta vazia: coloque MP3 nas pastas musicas/ e gere a grade.js de novo.");
      return r;
    }
    var item = itemManual || r.item;
    $("tituloAtual").textContent = textoExibicao(
      "titulo da musica (grade)", item.titulo || item.arquivo);
    var nomeBloco = textoExibicao(
      item.evento ? "nome do evento (programacao)"
                  : "nome do bloco (config)",
      item.bloco || (r.bloco && r.bloco.nome) || "");
    var detalhe = (rotulosTipo[item.tipo] || item.tipo) +
      (nomeBloco ? " - " + nomeBloco : "");
    if (r.proximo && !itemManual) {
      detalhe += " - a seguir: " + textoExibicao(
        "titulo da proxima musica (grade)", r.proximo.titulo || "");
    }
    $("detalheAtual").textContent = detalhe;
    var pct = itemManual
      ? (audio.duration ? (audio.currentTime / audio.duration) * 100 : 0)
      : (r.item.duracao ? (r.posicao / r.item.duracao) * 100 : 0);
    $("progresso").style.width = Math.max(0, Math.min(100, pct)) + "%";
    return r;
  }

  function atualizarBotoes() {
    var tocando = desejoTocar && !audio.paused;
    btnPlay.hidden = tocando;
    btnPause.hidden = !tocando;
  }

  function proximoSemFalha(linha, depoisDoIndice) {
    if (!linha || !linha.length) return null;
    for (var volta = 0; volta < linha.length; volta++) {
      var i = (depoisDoIndice + 1 + volta) % linha.length;
      if (!arquivosFalhos[linha[i].arquivo]) return { item: linha[i], indice: i };
    }
    return null;
  }

  /* Arquivo faltando/quebrado: pula para o proximo sem falha, uma vez so,
   * venha o sinal pelo evento error, pela rejeicao do play(), ou pelos dois
   * em qualquer ordem. Sem proximo bom: para e avisa, sem loop. */
  function tratarFalhaArquivo(arquivo, geracao, indice, origem) {
    if (falhaTratadaGeracao === geracao) return; /* segundo sinal da mesma falha */
    falhaTratadaGeracao = geracao;
    if (!desejoTocar || !arquivo) return;
    arquivosFalhos[arquivo] = true;
    errosSeguidos += 1;
    if (origem === "reject") suprimirProximoErro = true;
    if (errosSeguidos > 10) {
      desejoTocar = false;
      itemManual = null; indiceManual = -1;
      avisar("Muitos arquivos falharam seguidos. Confira se os MP3 foram enviados junto e gere a grade de novo.");
      atualizarBotoes();
      return;
    }
    var r = resultadoAgora();
    var base = (typeof indice === "number" && indice >= 0) ? indice : r.indice;
    var proximo = proximoSemFalha(r.linha, base);
    avisar("Um arquivo nao carregou e foi pulado: " + arquivo, true);
    if (proximo) {
      itemManual = proximo.item; indiceManual = proximo.indice;
      tocarItem(proximo.item, 0, proximo.indice);
    } else {
      desejoTocar = false;
      itemManual = null; indiceManual = -1;
      arquivoCarregado = "";
      avisar("Nenhum arquivo da grade carregou. Confira se os MP3 foram enviados junto e gere a grade de novo.");
      atualizarBotoes();
    }
  }

  function tratarRejeicaoPlay(erro, geracao, item, indice) {
    if (geracao !== geracaoPlay) return; /* rejeicao de tentativa velha: ignora */
    var nome = erro && erro.name;
    if (nome === "NotAllowedError") {
      /* Bloqueio de autoplay do navegador: nao e arquivo falho. */
      desejoTocar = false;
      toqueEl.hidden = false;
      atualizarBotoes();
      return;
    }
    if (nome === "AbortError") return; /* interrompido por pausa/troca de arquivo */
    tratarFalhaArquivo(item.arquivo, geracao, indice, "reject");
  }

  function tocarItem(item, posicao, indice) {
    geracaoPlay += 1;
    var geracao = geracaoPlay;
    ultimaSincronizacao = Date.now();
    var destino = Math.max(0, Math.min(posicao || 0,
      Math.max(0, (item.duracaoArquivo || item.duracao || 0) - 0.3)));
    function buscar() {
      if (geracao !== geracaoPlay) return;
      try { audio.currentTime = destino; } catch (e) { /* seek apos carregar */ }
    }
    if (arquivoCarregado !== item.arquivo) {
      arquivoCarregado = item.arquivo;
      audio.src = codificarCaminho(item.arquivo);
      audio.addEventListener("loadedmetadata", function () {
        if (geracao !== geracaoPlay) return;
        suprimirProximoErro = false;
        buscar();
      }, { once: true });
    } else {
      buscar();
    }
    /* play() ja, sem esperar metadata: arquivo faltando rejeita a promessa
     * (e/ou dispara error) e o pulo acontece em qualquer ordem. */
    var promessa = null;
    try { promessa = audio.play(); }
    catch (erro) { tratarRejeicaoPlay(erro, geracao, item, indice); }
    if (promessa && promessa.catch) {
      promessa.catch(function (erro) {
        tratarRejeicaoPlay(erro, geracao, item, indice);
      });
    }
    if ("mediaSession" in navigator) {
      try {
        navigator.mediaSession.metadata = new MediaMetadata({
          title: textoExibicao("titulo da musica (grade)",
            item.titulo || config.nome || "Radio"),
          artist: config.nome || "Sua Radio",
          artwork: [{ src: "icons/icon-512.png", sizes: "512x512", type: "image/png" }]
        });
      } catch (e) { /* sem MediaSession, segue sem */ }
    }
  }

  function tocarSincronizado() {
    var r = mostrar();
    if (!r.item) { desejoTocar = false; atualizarBotoes(); return; }
    toqueEl.hidden = true;
    if (arquivosFalhos[r.item.arquivo]) {
      /* O item da grade ja falhou: nao tenta de novo (sem loop), pula. */
      var proximo = proximoSemFalha(r.linha, r.indice);
      if (!proximo) {
        desejoTocar = false;
        itemManual = null; indiceManual = -1;
        avisar("Nenhum arquivo da grade carregou. Confira se os MP3 foram enviados junto e gere a grade de novo.");
        atualizarBotoes();
        return;
      }
      itemManual = proximo.item; indiceManual = proximo.indice;
      tocarItem(proximo.item, 0, proximo.indice);
      return;
    }
    itemManual = null; indiceManual = -1;
    tocarItem(r.item, r.posicao, r.indice);
  }

  btnPlay.addEventListener("click", function () {
    desejoTocar = true;
    errosSeguidos = 0;
    arquivosFalhos = Object.create(null); /* tentativa manual nova */
    tocarSincronizado();
    atualizarBotoes();
  });
  btnPause.addEventListener("click", function () {
    desejoTocar = false;
    geracaoPlay += 1; /* rejeicao pendente da tentativa pausada nao age */
    audio.pause();
    atualizarBotoes();
  });
  audio.addEventListener("play", atualizarBotoes);
  audio.addEventListener("pause", atualizarBotoes);
  audio.addEventListener("playing", function () {
    errosSeguidos = 0;
    suprimirProximoErro = false;
    toqueEl.hidden = true;
    atualizarBotoes();
  });
  audio.addEventListener("ended", function () {
    if (desejoTocar) tocarSincronizado();
  });

  /* Arquivo faltando/quebrado (sinal pelo evento error): mesmo pulo do
   * tratarFalhaArquivo, deduplicado contra a rejeicao do play(). */
  audio.addEventListener("error", function () {
    if (!desejoTocar || !arquivoCarregado) return;
    if (suprimirProximoErro) { suprimirProximoErro = false; return; }
    /* Error genuino preenche audio.error antes do evento; evento velho de
     * arquivo ja trocado chega com audio.error limpo. Se algum navegador
     * nao preencher, a rejeicao do play() ainda faz o pulo. */
    if (audio.error === null) return;
    if (audio.currentSrc) {
      var atual = audio.currentSrc;
      var decodificado = atual;
      try { decodificado = decodeURIComponent(atual); } catch (e) { /* mantem */ }
      var sufixo = function (s, fim) { return s.slice(-fim.length) === fim; };
      if (!sufixo(atual, codificarCaminho(arquivoCarregado)) &&
          !sufixo(decodificado, arquivoCarregado)) {
        return; /* error de arquivo velho, ja trocado */
      }
    }
    var indice = itemManual ? indiceManual : resultadoAgora().indice;
    tratarFalhaArquivo(arquivoCarregado, geracaoPlay, indice, "error");
  }, true);

  document.addEventListener("visibilitychange", function () {
    if (!document.hidden && desejoTocar) tocarSincronizado();
  });
  if ("mediaSession" in navigator) {
    try {
      navigator.mediaSession.setActionHandler("play", function () { btnPlay.click(); });
      navigator.mediaSession.setActionHandler("pause", function () { btnPause.click(); });
    } catch (e) { /* opcional */ }
  }

  /* ---------- relogio grande + data estavel ------------------------------- */
  var ultimaData = "";
  function relogio() {
    /* Relogio da tela = hora da radio (fuso fixo), igual para
     * todo ouvinte. */
    var naRadio = motor.agoraNaRadio(config, new Date());
    var p = function (n) { return (n < 10 ? "0" : "") + n; };
    $("hora").textContent = p(naRadio.hora) + ":" + p(naRadio.minuto) + ":" + p(naRadio.segundo);
    var data = new Date(Date.UTC(naRadio.ano, naRadio.mes - 1, naRadio.dia))
      .toLocaleDateString("pt-BR",
      { weekday: "long", day: "numeric", month: "long", year: "numeric",
        timeZone: "UTC" });
    if (data !== ultimaData) { ultimaData = data; $("data").textContent = data; }
  }

  setInterval(function () {
    relogio();
    var r = mostrar();
    /* Deriva (buffer, segundo plano): volta para o ponto da grade. */
    if (desejoTocar && !itemManual && r.item && !audio.paused &&
        arquivoCarregado === r.item.arquivo && audio.readyState >= 2 &&
        Date.now() - ultimaSincronizacao > 10000 &&
        Math.abs(audio.currentTime - r.posicao) > 5) {
      tocarItem(r.item, r.posicao, r.indice);
    } else if (desejoTocar && !itemManual && r.item && !audio.paused &&
        arquivoCarregado && arquivoCarregado !== r.item.arquivo) {
      tocarSincronizado(); /* virou o item da grade */
    }
  }, 500);
  relogio();
  mostrar();

  /* ---------- volume/mute/autoplay (preferencia do ouvinte) --------------- */
  var volumeEl = $("volume");
  var volumeSalvo = null;
  try { volumeSalvo = localStorage.getItem("radio-volume"); } catch (e) { /* sem storage */ }
  var volumeInicial = volumeSalvo !== null ? Number(volumeSalvo)
    : (isFinite(config.volumePadrao) ? config.volumePadrao : 0.9);
  audio.volume = Math.max(0, Math.min(1, volumeInicial));
  volumeEl.value = Math.round(audio.volume * 100);
  volumeEl.addEventListener("input", function () {
    audio.volume = Number(volumeEl.value) / 100;
    audio.muted = audio.volume === 0;
    $("btnMute").innerHTML = audio.muted ? "&#128263;" : "&#128266;";
    try { localStorage.setItem("radio-volume", String(audio.volume)); } catch (e) { /* ok */ }
  });
  $("btnMute").addEventListener("click", function () {
    audio.muted = !audio.muted;
    this.innerHTML = audio.muted ? "&#128263;" : "&#128266;";
    this.setAttribute("aria-label", audio.muted ? "Ativar o som" : "Silenciar");
  });

  var autoplayEl = $("autoplay");
  var autoplaySalvo = null;
  try { autoplaySalvo = localStorage.getItem("radio-autoplay"); } catch (e) { /* sem storage */ }
  autoplayEl.checked = autoplaySalvo !== null ? autoplaySalvo === "1" : !!config.autoplay;
  autoplayEl.addEventListener("change", function () {
    try { localStorage.setItem("radio-autoplay", autoplayEl.checked ? "1" : "0"); } catch (e) { /* ok */ }
  });
  if (autoplayEl.checked) {
    desejoTocar = true;
    tocarSincronizado(); /* se o navegador bloquear: "Toque para ouvir" */
  }

  /* ---------- instalar / compartilhar / copiar ---------------------------- */
  var promptInstalar = null;
  window.addEventListener("beforeinstallprompt", function (e) {
    e.preventDefault();
    promptInstalar = e;
    $("btnInstalar").hidden = false;
  });
  $("btnInstalar").addEventListener("click", function () {
    if (!promptInstalar) return;
    promptInstalar.prompt();
    promptInstalar.userChoice.then(function () {
      promptInstalar = null;
      $("btnInstalar").hidden = true;
    });
  });
  window.addEventListener("appinstalled", function () { $("btnInstalar").hidden = true; });

  $("btnCompartilhar").addEventListener("click", function () {
    var dados = { title: config.nome || "Sua Radio", text: "Ouca a radio:", url: location.href };
    if (navigator.share) {
      navigator.share(dados).catch(function () { /* ouvinte cancelou */ });
    } else {
      $("btnCopiar").click();
    }
  });
  $("btnCopiar").addEventListener("click", function () {
    function feito() { avisar("Link copiado.", true); }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(location.href).then(feito, function () {
        avisar("Copie o link da barra de endereco: " + location.href);
      });
    } else {
      avisar("Copie o link da barra de endereco: " + location.href);
    }
  });

  /* ---------- PWA: offline da casca (audios nao sao precacheados) --------- */
  if ("serviceWorker" in navigator &&
      (location.protocol === "https:" || location.hostname === "127.0.0.1" ||
       location.hostname === "localhost")) {
    navigator.serviceWorker.register("sw.js").catch(function () { /* segue sem offline */ });
  }
})();
