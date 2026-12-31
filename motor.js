/* motor.js - Grade deterministica da Radio GitHub Automatica v3.2.2.
 *
 * v3.2.1 (sem mudar a linha padrao): supressao de
 * sinal/hora suprime no maximo UMA marca automatica de
 * cada tipo, a mais proxima do inicio do evento dentro
 * de supressaoSinalHoraMinutos (teto 1440 declarado),
 * somente do mesmo dia civil da radio do evento -
 * supressao grande nao come o 00:00 do dia seguinte nem
 * apaga o dia (evento 23:55 com 1440 suprime so a marca
 * mais proxima daquele dia/tipo, as demais tocam);
 * comercial explicito idem classe (uma marca do mesmo
 * dia, ate 10 min antes ou colada ate 5 min depois);
 * campo invalido nao converte em silencio
 * (fracao/texto/true em campo inteiro, "false" em texto,
 * abaixo do minimo = invalido nomeado em
 * linha.diagnosticoConfig/validarConfig, igual ao app;
 * acima do teto corta no teto nomeando o corte);
 * repeticao minima semeia a virada do dia-ancora com a
 * linha de ontem (relaxamento de virada nomeado em
 * diagnosticoRepeticao.virada + efetivoPorBloco);
 * artista normaliza acento/caixa e prefixo de faixa.
 *
 * v3.2.0: sinal e hora certa com marcas INDEPENDENTES e
 * editaveis (sinalMinutos/horaCertaMinutos, quantidade,
 * modo/janela por tipo, sinalHoraOrdem), supressao por
 * proximidade de evento configuravel
 * (supressaoSinalHoraMinutos, 0 desliga), comerciais
 * global/modo e minuto 0, vinhetaPasta escolhida,
 * espacamentoInsercaoVinhetaMusicas, repeticao minima de
 * musica/artista deterministica com relaxamento exposto
 * em linha.diagnosticoRepeticao (nao enumeravel) e
 * pastasNovasNaRotacao. Bloco sobrescreve qualquer campo.
 * SEM os campos novos a linha e byte a byte a da v3.1.7:
 * sinal ausente segue o legado horaCerta (false desliga
 * sinal+hora; modo/janela da hora valem para o sinal).
 * Prioridade em marca coincidente: sinal/hora (ordem
 * sinalHoraOrdem) > comercial > insercao/vinheta.
 * Opcoes da marca valem pelo bloco do inicio da hora dela
 * (igual comerciaisMinutos desde a v1.x).
 *
 * v3.0.8: getter que lanca (ou funcao/Date/classe/ciclo) em
 * config/grade nao mata o motor: a entrada exportada sanitiza
 * dados simples (objeto simples/lista/primitivos) e o campo
 * ilegivel/invalido vale como ausente/padrao. Objeto/lista sao sempre
 * copiados para dado simples proprio (v3.0.9, com memo,
 * entao referencia compartilhada continua compartilhada).
 * v3.0.4: cadencia automatica conta SO musica automatica/
 * preenchimento - musica de sequencia explicita de evento
 * congela os contadores (sem divida nem rajada depois; a taxa
 * do dia cai no bloco explicito, declarado e avisado na
 * ferramenta); pelo menos 1 musica entre insercao e vinheta
 * automatica nos dois sentidos (nada colado); vinheta/comercial
 * automatico zera insercao da mesma pasta.
 * v3.0.2: insercoes/vinheta com ALTERNANCIA JUSTA (vence quem esta
 * mais atrasado em relacao a propria cadencia; aCadaMusicas=1 nao
 * mata outra insercao nem a vinheta); pai/filho e a MESMA FAMILIA
 * para supressao/contador de insercao (base chamadas/sub suprime
 * insercao chamadas e vice-versa); resolverPasta exportado para o
 * app canonizar alias (gospel = musicas/gospel) e avisar igual.

 * v3.0: hora-certa HHMM de verdade (minuto exato do evento, virada
 * HH00, mapeamento relogio 12h quando faltam 13-23, legado
 * sinal/hora-00..23 mantido); rotacao automatica de vinheta so
 * vinhetas/*.mp3 diretos + vinhetas/padrao/** (outras subpastas so
 * por evento/insercao; passo pasta "vinhetas" continua pool total
 * explicito, passo tipo "vinheta" usa a rotacao padrao); insercoes
 * automaticas por pasta do config (insercoesAutomaticas), com
 * prioridade hora > comercial > insercao > vinheta.
 *
 * RADIO VIRTUAL SINCRONIZADA, NAO E STREAM: nao ha servidor tocando
 * 24h. Cada navegador calcula, a partir da grade (config.js +
 * grade.js + programacao.js) e do FUSO FIXO DA RADIO (config
 * fusoRadio, padrao America/Fortaleza), o que esta tocando agora na
 * radio, e entra no meio do arquivo na posicao calculada. Todos os
 * ouvintes, em qualquer lugar/fuso, ouvem a MESMA programacao no
 * mesmo instante (o clique inicial no play e exigido pelo
 * navegador); no dia seguinte, no fuso da radio, a ordem muda
 * (semente = data da radio). Fuso invalido no config: aviso e vale
 * o padrao America/Fortaleza (fail-closed, nunca o fuso do
 * ouvinte em silencio).
 *
 * EVENTOS PROGRAMADOS (programacao.js, editaveis no Montar_Programacao):
 * cada evento tem horario, nome, dias da semana e uma SEQUENCIA de passos
 * na ordem escolhida (pasta, arquivo especifico, sinal de hora, hora
 * certa, vinheta, comercial). Regras exatas:
 * - No horario do evento a sequencia comeca. inicioModo "cortar" (padrao
 *   do modelo): corta o item automatico atual no horario. "aguardar": o
 *   item atual termina se acabar ate janelaSegundos depois do horario;
 *   se acabaria alem, corta no horario e a sequencia comeca na hora.
 * - Passo de pasta: toca `quantidade` arquivos da pasta (rotacao do dia,
 *   sem repetir ate esgotar). Passo "ateProximoEvento": aquela pasta vira
 *   a base ate o proximo evento, COM as regras automaticas por cima
 *   (vinheta a cada N, comercial nas marcas, hora certa na virada).
 * - Arquivo especifico toca exatamente ele (quantidade vezes). Sinal e
 *   hora certa tocam os arquivos de hora-certa/ (hora certa = minuto
 *   exato do evento, ex.: evento 07:05 toca 0705.mp3; legado
 *   hora-07.mp3 continua como reserva).
 * - Sequencia que acaba antes do proximo evento: preenche com a ultima
 *   pasta de musica da sequencia (ou a pasta do bloco vigente, se nao
 *   houver), com as regras automaticas. Nunca buraco/silencio.
 * - Item da sequencia e cortado no horario do proximo evento (o proximo
 *   evento tem prioridade), EXCETO se o proximo evento for "aguardar" e
 *   o item explicito em curso terminar ate janelaSegundos depois do
 *   horario dele: ai o item termina inteiro e o proximo evento comeca
 *   atrasado (passos restantes da sequencia anterior nao tocam). Se o
 *   item acabaria alem da janela, corta no horario do proximo evento.
 *   Passos depois de um "ateProximoEvento" nao tocam (a ferramenta
 *   recusa salvar assim).
 * - Caixa da pasta/arquivo nao importa na classificacao nem na fila:
 *   "Comerciais", "Comerciais/c1.mp3", "VINHETAS", bloco "Musicas/Manha"
 *   x passo "musicas/manha" (e atalho "gospel" x "musicas/gospel")
 *   classificam igual, suprimem/zeram igual e compartilham a mesma fila
 *   (sem repetir a mesma musica colada entre bloco e evento).
 * - Colisoes com o automatico (evento tem prioridade, sem duplicar):
 *   * sequencia com sinal/hora certa - inclusive arquivo especifico
 *     de hora-certa/ que existe na grade (sinal.mp3, 0705.mp3, hora-07.mp3,
 *     qualquer caixa, v2.0) - suprime no maximo UMA marca
 *     automatica de cada tipo, a mais proxima do inicio do
 *     evento se estiver a ate supressaoSinalHoraMinutos
 *     (padrao 10, teto 1440) dele, somente marca do mesmo
 *     dia civil da radio do evento (v3.2.1): 07:05 e 06:59
 *     suprimem a das 07:00, 07:11/07:49 nao suprimem nenhuma
 *     com o padrao, evento 23:55 com supressao 1440 suprime
 *     so a marca mais proxima daquele dia/tipo - o 00:00 do
 *     dia seguinte e as demais marcas tocam. Fora do alcance,
 *     o sinal/hora explicito e extra programado e a
 *     automatica toca normal;
 *   * sequencia com comercial suprime no maximo UMA marca
 *     automatica de comercial do mesmo dia, a elegivel mais
 *     proxima (ate 10 min antes do inicio do evento ou
 *     colada ate 5 min depois), e a colada depois do
 *     comercial explicito;
 *   * marca automatica de hora/comercial atrasada so toca se o atraso
 *     couber no teto declarado (hora: horaCertaJanelaSegundos, padrao
 *     180 s; comercial: janelaComercialSegundos, padrao 300 s) - vale
 *     tambem quando a marca caiu durante a espera de um evento
 *     "aguardar" ou durante a sequencia explicita; alem do teto a marca
 *     e PULADA, nao empilha nem toca atrasada sem limite;
 *   * vinheta explicita zera o contador da vinheta automatica;
 *   * base "ate o proximo evento" de vinheta/comercial (inclusive
 *     subpasta vinhetas/sub, comerciais/sub, qualquer caixa), se
 *     NAO-VAZIA, zera o contador E suprime a marca DESDE A ENTRADA
 *     na base (as duas, cruzado), mesmo se a sequencia anterior
 *     deixou vinheta/marca ja devida; base vazia nao zera nem
 *     suprime (nao toca, o automatico continua).
 * - Pasta/arquivo faltando ou vazio: o passo e pulado (a ferramenta
 *   avisa/recusa ao salvar), nunca trava nem entra em loop e NUNCA
 *   cai para "todas as musicas" no lugar da pasta escolhida. Pasta
 *   nova (musicas/gospel, louvores, so com subpastas) toca pelo pool
 *   recursivo da grade; caminho normaliza ("musicas//manha" vale);
 *   backups/hora-certa/slides como pasta nao tocam. So a pasta do
 *   BLOCO automatico vazia usa as outras musicas (manual).
 * - Sem eventos (programacao vazia/ausente/inativos): comportamento
 *   identico ao da v1.1 (so blocos + regras automaticas).
 *
 * Este arquivo e puro (sem DOM) e testavel em Node:
 *   const motor = require("./motor.js");
 *   motor.itemAtual(config, grade, new Date());
 * Eventos sao lidos de config.eventos, config.programacao.eventos ou
 * grade.programacao.eventos (nesta ordem).
 */
(function (global) {
  "use strict";

  var PASTAS = ["madrugada", "manha", "tarde", "noite"];
  var SEGUNDOS_DIA = 86400;
  /* Proximidade (s) para o sinal/hora explicito substituir a hora
   * automatica mais proxima: ate 10 min antes ou depois da marca. */
  var JANELA_SUPRESSAO_HORA_SEGUNDOS = 600;

  var FUSO_RADIO_PADRAO = "America/Fortaleza";
  var PADROES = {
    fusoRadio: FUSO_RADIO_PADRAO,
    vinhetaACada: 3,
    comerciais: true,
    comerciaisMinutos: [15, 30, 45],
    comerciaisPorIntervalo: 2,
    comerciaisModo: "aguardar", /* "aguardar" ou "cortar" */
    janelaComercialSegundos: 300,
    sinal: true,
    sinalMinutos: [0],
    sinalQuantidade: 1,
    sinalModo: "aguardar",
    sinalJanelaSegundos: 180,
    horaCerta: true,
    horaCertaMinutos: [0],
    horaCertaQuantidade: 1,
    horaCertaModo: "aguardar", /* "aguardar" ou "cortar" */
    horaCertaJanelaSegundos: 180,
    sinalHoraOrdem: "sinal-hora", /* ou "hora-sinal" */
    supressaoSinalHoraMinutos: 10,
    vinhetaPasta: "",
    espacamentoInsercaoVinhetaMusicas: 1,
    repeticaoMinimaMusicaMinutos: 0,
    repeticaoMinimaArtistaMinutos: 0,
    pastasNovasNaRotacao: false
  };
  /* Tetos v3.2.0 UNIFICADOS app=motor (declarados tambem
   * no config.js): valor acima do teto e cortado no teto
   * com aviso nomeando no app; tipo errado volta ao
   * nivel seguinte/padrao, sem matar o app. */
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

  /* Tetos anti-congelamento (v3.0.9), iguais no app e no Resumo
   * da ferramenta (que avisam nomeando): alem das primeiras
   * 1.000 entradas de blocos/insercoesAutomaticas o resto e
   * ignorado, em vez de saturacao/linha quadraticas travarem
   * o navegador com config plantado de 5.000 blocos/regras. */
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

  var BLOCOS_PADRAO = [
    { nome: "Madrugada", inicio: "00:00", fim: "05:00", dias: [0, 1, 2, 3, 4, 5, 6], pasta: "madrugada" },
    { nome: "Manha", inicio: "05:00", fim: "12:00", dias: [0, 1, 2, 3, 4, 5, 6], pasta: "manha" },
    { nome: "Tarde", inicio: "12:00", fim: "18:00", dias: [0, 1, 2, 3, 4, 5, 6], pasta: "tarde" },
    { nome: "Noite", inicio: "18:00", fim: "24:00", dias: [0, 1, 2, 3, 4, 5, 6], pasta: "noite" }
  ];

  /* ---------- leitura segura de dados simples (v3.0.8) ----------
   * Config/grade editados na mao (ou plantados) podem trazer getter
   * que lanca, funcao, Date, classe, ciclo ou aninhamento absurdo.
   * Nada disso mata o motor: a sanitizacao ciente dos campos
   * conhecidos de cada documento (config/grade/programacao)
   * devolve dado simples com o campo ilegivel/invalido OMITIDO
   * (vale como ausente/padrao) e campo desconhecido omitido
   * SEM ler o valor. Objeto/lista conhecidos sao copiados:
   * Proxy imitando dado limpo ou getter herdado nao volta com
   * a referencia original; a copia so tem campo proprio lido
   * uma vez aqui (herdado, enumeravel ou nao, nao entra;
   * buraco de lista vira ausente). Memo por identidade+spec:
   * referencia compartilhada continua uma so. Ciclo fecha
   * como campo ausente; orcamento de nos e por documento e
   * por campo de topo, lista/objeto acima do teto trunca nas
   * primeiras entradas. Mapas chaveados por nome do usuario
   * sao sem prototipo: pasta constructor/__proto__/toString
   * e pasta comum. */
  var ESPERADO_LEGIVEL = "valor legivel (a leitura do campo lancou erro)";
  var ESPERADO_DADO_SIMPLES =
    "dado simples (texto, numero, true/false, lista ou objeto simples)";
  /* Motor nao avisa (quem avisa nomeando e o app/Resumo); os
   * stubs mantem o sanitizador identico nos dois arquivos. */
  function avisarDadoInvalido() {}
  function avisarConfig() {}
  function avisarTextoLivre() {}
  var DADO_INVALIDO = {};
  var PROFUNDIDADE_MAX_DADOS = 32;
  /* Orcamento de nos (objetos/listas) POR CAMPO de topo do
   * documento: lixo num campo nao consome o orcamento da grade
   * nem dos outros campos, e campo desconhecido nem e lido. */
  var NOS_MAX_POR_CAMPO = 250000;
  var ITENS_MAX_LISTA = 100000;
  var SANITIZAR_AVISA = false;
  var LIMITE_AVISOS_DADOS = 20; /* igual ao app (motor nao avisa) */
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
  /* Redes: mapa livre (v3.2.1): chave nova do GUI entra na
   * ordem/caixa escritas; conhecidas mantem rotulo no app.
   * Valor continua primitivo (texto); app valida a URL. */
  var SPEC_REDES = specMapa(SPEC_PRIM);
  var SPEC_HORA_CERTA = specObjeto({
    /* sinal null e forma gerada legitima (sem arquivo de sinal) */
    sinal: specNuloOu(SPEC_ITEM), horas: specMapa(SPEC_ITEM),
    minutos: specMapa(SPEC_ITEM), outros: SPEC_LISTA_ITEM
  });
  var SPEC_CONFIG = specObjeto({
    nome: SPEC_PRIM, slogan: SPEC_PRIM, mostrarNomeSlogan: SPEC_PRIM,
    fusoRadio: SPEC_PRIM,
    autoplay: SPEC_PRIM, volumePadrao: SPEC_PRIM,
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
          : "") + "; vale o padrao)");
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
  /* ---------- semente e embaralhamento deterministico ---------- */

  function hashTexto(texto) {
    var h = 2166136261 >>> 0;
    var s = String(texto);
    for (var i = 0; i < s.length; i++) {
      h ^= s.charCodeAt(i);
      h = Math.imul(h, 16777619);
    }
    return h >>> 0;
  }

  function gerador(semente) {
    var a = hashTexto(semente) || 1;
    return function () {
      a |= 0; a = (a + 0x6D2B79F5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function embaralhar(lista, semente) {
    var copia = (lista || []).slice();
    var rnd = gerador(semente);
    for (var i = copia.length - 1; i > 0; i--) {
      var j = Math.floor(rnd() * (i + 1));
      var tmp = copia[i]; copia[i] = copia[j]; copia[j] = tmp;
    }
    return copia;
  }

  /* Fila sem repetir: embaralha com a semente do dia; ao esgotar, reembaralha
   * com semente do ciclo seguinte, evitando repetir de imediato a ultima. */
  function criarFila(itens, sementeBase) {
    var ciclo = 0;
    var fila = [];
    var posicao = 0; /* indice, nao shift(): shift e quadratico
                        em pool grande (v3.0.9) */
    var ultimoArquivo = null;
    return {
      tamanho: itens.length,
      proximo: function () {
        if (!itens.length) return null;
        if (posicao >= fila.length) {
          fila = embaralhar(itens, sementeBase + "|ciclo" + ciclo);
          posicao = 0;
          ciclo += 1;
          if (fila.length > 1 && fila[0].arquivo === ultimoArquivo) {
            var tmp = fila[0]; fila[0] = fila[1]; fila[1] = tmp;
          }
        }
        var item = fila[posicao];
        posicao += 1;
        ultimoArquivo = item.arquivo;
        return item;
      }
    };
  }

  /* ---------- utilidades de horario/bloco ---------- */

  function minutosDe(hhmm, padrao) {
    if (typeof hhmm === "number" && isFinite(hhmm)) return hhmm;
    var m = /^(\d{1,2}):(\d{2})$/.exec(String(hhmm || "").trim());
    if (!m) return padrao;
    var v = parseInt(m[1], 10) * 60 + parseInt(m[2], 10);
    if (v < 0 || v > 1440) return padrao;
    return v;
  }

  function diaDaSemana(ano, mes, dia) {
    return new Date(Date.UTC(ano, mes - 1, dia)).getUTCDay(); /* 0=domingo */
  }

  /* Horario/dias do bloco pre-parseados uma vez por objeto
   * (v3.0.9): blocoEm e chamado por item/marca da linha e
   * reparsear "HH:MM" de ate 1.000 blocos a cada chamada era
   * quadratico. Dias viram MASCARA de bits (v3.1.1, sem
   * indexOf em lista gigante; para de varrer com 0-6
   * completos) - bloco de documento marcado com dias
   * gigante tambem nao trava. Sem dia valido = todos os
   * dias (127), igual ao sanitizador/app. Bloco e dado
   * sanitizado (copia), nao muda. */
  function mascaraDias(dias) {
    var mascara = 0;
    if (Array.isArray(dias)) {
      var limite = Math.min(dias.length, ITENS_MAX_LISTA);
      for (var i = 0; i < limite && mascara !== 127; i++) {
        var d = dias[i];
        if (typeof d === "number" && d >= 0 && d <= 6 &&
            Math.floor(d) === d) mascara |= 1 << d;
      }
    }
    return mascara || 127;
  }
  /* dias unicos 0-6 na ordem da 1a ocorrencia (evento); sem
   * dia valido devolve todos, igual ao sanitizador/app. */
  function diasUnicos(dias) {
    var mascara = 0, saida = [];
    if (Array.isArray(dias)) {
      var limite = Math.min(dias.length, ITENS_MAX_LISTA);
      for (var i = 0; i < limite && mascara !== 127; i++) {
        var d = dias[i];
        if (typeof d === "number" && d >= 0 && d <= 6 &&
            Math.floor(d) === d && !(mascara & (1 << d))) {
          mascara |= 1 << d;
          saida.push(d === 0 ? 0 : d);
        }
      }
    }
    return saida.length ? saida : [0, 1, 2, 3, 4, 5, 6];
  }
  var cacheHorarioBloco =
    (typeof WeakMap === "function") ? new WeakMap() : null;
  function horarioBloco(b) {
    var h = cacheHorarioBloco ? cacheHorarioBloco.get(b) : null;
    if (!h) {
      h = {
        ini: minutosDe(b.inicio, 0),
        fim: minutosDe(b.fim, 1440),
        diasMascara: mascaraDias(b.dias)
      };
      if (cacheHorarioBloco) cacheHorarioBloco.set(b, h);
    }
    return h;
  }

  function blocoEm(config, ano, mes, dia, segundosDoDia) {
    var blocos = (config && Array.isArray(config.blocos) &&
      config.blocos.length) ? config.blocos : BLOCOS_PADRAO;
    var hoje = diaDaSemana(ano, mes, dia);
    var ontem = (hoje + 6) % 7;
    var min = segundosDoDia / 60;
    var total = Math.min(blocos.length, BLOCOS_MAX);
    for (var i = 0; i < total; i++) {
      var b = blocos[i];
      if (!b || typeof b !== "object") continue;
      var horario = horarioBloco(b);
      var ini = horario.ini, fim = horario.fim;
      var diasMascara = horario.diasMascara;
      if (ini === fim) continue;
      if (ini < fim) {
        if ((diasMascara & (1 << hoje)) && min >= ini && min < fim) {
          return b;
        }
      } else {
        /* bloco que atravessa a meia-noite, ex.: 22:00-02:00 */
        if ((diasMascara & (1 << hoje)) && min >= ini) return b;
        if ((diasMascara & (1 << ontem)) && min < fim) return b;
      }
    }
    return { nome: "Programacao", inicio: "00:00", fim: "24:00", dias: [0, 1, 2, 3, 4, 5, 6], pasta: "todas" };
  }

  /* Cache por identidade da lista: pool grande compartilhado
   * entre pastas nao e refiltrado por chave/regra. Lista de
   * grade bruta vira copia nova a cada sanitizacao (cache
   * nao fica velho); lista de grade marcada/copia sanitizada
   * e dado conhecido que nao muda (mesma premissa dos
   * caches por grade). Quem recebe nao muta a lista. */
  var cacheItensValidos =
    (typeof WeakMap === "function") ? new WeakMap() : null;
  function itensValidos(lista) {
    if (!Array.isArray(lista)) return [];
    if (cacheItensValidos && cacheItensValidos.has(lista)) {
      return cacheItensValidos.get(lista);
    }
    var validos = lista.filter(function (it) {
      return it && typeof it.arquivo === "string" && it.arquivo &&
        isFinite(it.duracao) && it.duracao > 0;
    });
    if (cacheItensValidos) cacheItensValidos.set(lista, validos);
    return validos;
  }

  /* Pastas que nunca sao pool de passo (a ferramenta recusa salvar;
   * aqui, programacao plantada com elas e pulada, nao toca). */
  var TOPOS_PROIBIDOS_PASTA = ["backups", ".git", "icons", "logo",
    "slides", "hora-certa"];
  var TOPOS_PROIBIDOS_ARQUIVO = ["backups", ".git", "icons", "logo",
    "slides"]; /* hora-certa como arquivo especifico toca de verdade */

  function topoDe(caminhoNorm) {
    return String(caminhoNorm || "").split("/")[0].toLowerCase();
  }

  /* ---------- pastas/arquivos da grade (eventos) ---------- */

  /* "musicas//manha", "./musicas/./manha/", "musicas\manha" ->
   * "musicas/manha". "." -> "". ".." fica (nao casa com nada: pula). */
  function normalizarCaminho(caminho) {
    if (typeof caminho !== "string") return "";
    return caminho.trim().replace(/\\/g, "/").split("/")
      .filter(function (parte) { return parte !== "" && parte !== "."; })
      .join("/");
  }

  /* "manha"/"Manha" -> "musicas/manha"; "vinhetas"/"comerciais"/
   * "musicas/gospel"/pasta nova qualquer ficam como estao. */
  function normalizarPasta(pasta) {
    var p = normalizarCaminho(pasta);
    var pMin = p.toLowerCase();
    if (p.indexOf("/") < 0 &&
        (PASTAS.indexOf(pMin) >= 0)) {
      return "musicas/" + pMin;
    }
    if (pMin === "vinhetas" || pMin === "comerciais") return pMin;
    return p;
  }

  function objetoSeguro(valor) {
    return (valor && typeof valor === "object" &&
      !Array.isArray(valor)) ? valor : {};
  }

  /* Busca em mapa da grade sem diferenciar caixa ("musicas/Gospel"
   * na grade, passo "musicas/gospel" digitado no Windows). Devolve a
   * CHAVE real do mapa, para a pasta canonica ser a mesma venha ela do
   * bloco ("Musicas/Manha") ou do passo ("musicas/manha"). */
  /* Indice minusculas->chave real por mapa (v3.0.9), construido
   * uma vez por objeto-mapa: resolverPasta por regra/passo
   * varrendo todas as chaves da grade era quadratico (1.000
   * regras x milhares de pastas). Primeira chave de cada
   * minuscula vence, igual a varredura antiga; acerto exato
   * continua tendo precedencia. Mapa e copia sanitizada. */
  var cacheIndiceMapa =
    (typeof WeakMap === "function") ? new WeakMap() : null;
  function buscarChaveNoMapa(mapa, chave) {
    if (!chave) return null;
    if (Object.prototype.hasOwnProperty.call(mapa, chave)) return chave;
    var alvo = chave.toLowerCase();
    if (cacheIndiceMapa && mapa && typeof mapa === "object") {
      var indice = cacheIndiceMapa.get(mapa);
      if (!indice) {
        indice = Object.create(null);
        Object.keys(mapa).forEach(function (k) {
          var baixa = k.toLowerCase();
          if (!(baixa in indice)) indice[baixa] = k;
        });
        cacheIndiceMapa.set(mapa, indice);
      }
      return (alvo in indice) ? indice[alvo] : null;
    }
    var chaves = Object.keys(mapa);
    for (var i = 0; i < chaves.length; i++) {
      if (chaves[i].toLowerCase() === alvo) return chaves[i];
    }
    return null;
  }

  function buscarNoMapa(mapa, chave) {
    var real = buscarChaveNoMapa(mapa, chave);
    return real === null ? null : mapa[real];
  }

  /* Todas as musicas validas, sem repetir arquivo: periodos, pasta
   * nova (musicas/gospel, louvores), musicas/ inteira e MP3 na raiz.
   * Vinheta/comercial/hora-certa/slides/backups nao sao musica. */
  /* Caches por identidade da grade sanitizada (copia do
   * sanitizador) OU marcada como conhecida pelo app
   * (v3.1.1: sem reconhecer a marcada, o caminho do app
   * refazia todasMusicas/mapa/resolver a cada chamada e
   * pool grande ficava muito mais lento que no motor
   * direto). Marcar e afirmar dado simples conhecido que
   * nao muda; mutacao profunda depois de marcar/copiar
   * pode deixar cache velho - pools exportados sao copias
   * da lista, itens sao compartilhados como antes. */
  var cachePorGrade =
    (typeof WeakMap === "function") ? new WeakMap() : null;
  function cacheDaGrade(grade) {
    if (!cachePorGrade || !grade || typeof grade !== "object" ||
        (!copiaConhecida(grade, SPEC_GRADE) &&
         !documentoMarcado(grade, SPEC_GRADE))) {
      return null;
    }
    var cache = cachePorGrade.get(grade);
    if (!cache) {
      cache = { resolver: Object.create(null), todas: null,
                mapa: null, vinhetaAuto: null,
                novas: Object.create(null) };
      cachePorGrade.set(grade, cache);
    }
    return cache;
  }

  function todasMusicas(grade) {
    var cacheTodas = cacheDaGrade(grade);
    if (cacheTodas && cacheTodas.todas) return cacheTodas.todas;
    var vistos = Object.create(null);
    var saida = [];
    /* Mesma lista sob varias pastas/periodos entra uma vez
     * (pool grande compartilhado nao vira quadratico). */
    var listasJuntadas =
      (typeof WeakSet === "function") ? new WeakSet() : null;
    function juntar(lista) {
      if (listasJuntadas && lista && typeof lista === "object") {
        if (listasJuntadas.has(lista)) return;
        listasJuntadas.add(lista);
      }
      itensValidos(lista).forEach(function (item) {
        var chave = normalizarCaminho(item.arquivo).toLowerCase();
        if (!vistos[chave]) { vistos[chave] = true; saida.push(item); }
      });
    }
    var musicas = objetoSeguro(grade && grade.musicas);
    Object.keys(musicas).forEach(function (p) { juntar(musicas[p]); });
    var pastas = objetoSeguro(grade && grade.pastas);
    Object.keys(pastas).forEach(function (p) {
      var topo = topoDe(normalizarCaminho(p));
      if (topo !== "vinhetas" && topo !== "comerciais" &&
          TOPOS_PROIBIDOS_PASTA.indexOf(topo) < 0) {
        juntar(pastas[p]);
      }
    });
    var arquivos = objetoSeguro(grade && grade.arquivos);
    Object.keys(arquivos).forEach(function (rel) {
      var topo = topoDe(normalizarCaminho(rel));
      if (topo !== "vinhetas" && topo !== "comerciais" &&
          TOPOS_PROIBIDOS_PASTA.indexOf(topo) < 0) {
        juntar([arquivos[rel]]);
      }
    });
    if (cacheTodas) cacheTodas.todas = saida;
    return saida;
  }

  /* Resolve a pasta para {pool, canonica}: canonica e o caminho real
   * da grade em minusculas ("musicas/manha", "vinhetas", "louvores"),
   * igual para bloco e passo com caixas/atalhos diferentes - e ela que
   * identifica a fila compartilhada. Pasta vazia/inexistente/proibida
   * devolve pool [] e o passo e PULADO - nunca cai para "todas as
   * musicas" (isso so vale para a pasta do bloco, resolverBloco). */
  function resolverPasta(grade, pasta) {
    var p = normalizarPasta(pasta);
    var cacheResolver = cacheDaGrade(grade);
    if (cacheResolver && (p in cacheResolver.resolver)) {
      return cacheResolver.resolver[p];
    }
    var resolvido = resolverPastaSemCache(grade, p);
    if (cacheResolver) cacheResolver.resolver[p] = resolvido;
    return resolvido;
  }
  function resolverPastaSemCache(grade, p) {
    if (!p) return { pool: [], canonica: "" };
    var pMin = p.toLowerCase();
    if (TOPOS_PROIBIDOS_PASTA.indexOf(topoDe(p)) >= 0) {
      return { pool: [], canonica: pMin };
    }
    var pastas = objetoSeguro(grade && grade.pastas);
    var chave = buscarChaveNoMapa(pastas, p);
    if (chave !== null) {
      var pool = itensValidos(pastas[chave]);
      if (pool.length) return { pool: pool, canonica: chave.toLowerCase() };
      /* pasta existe mas vazia na grade: tenta os campos conhecidos */
    }
    /* grade antiga (v1.1, sem grade.pastas): monta dos campos conhecidos */
    if (pMin === "vinhetas") {
      return { pool: itensValidos(grade && grade.vinhetas), canonica: "vinhetas" };
    }
    if (pMin === "comerciais") {
      return { pool: itensValidos(grade && grade.comerciais), canonica: "comerciais" };
    }
    if (pMin.indexOf("musicas/") === 0 &&
        p.indexOf("/", "musicas/".length) < 0) {
      var nome = p.slice("musicas/".length);
      var chaveMus = buscarChaveNoMapa(
        objetoSeguro(grade && grade.musicas), nome);
      if (chaveMus !== null) {
        return { pool: itensValidos(grade.musicas[chaveMus]),
                 canonica: "musicas/" + chaveMus.toLowerCase() };
      }
      return { pool: [], canonica: pMin };
    }
    if (p.indexOf("/") < 0) {
      /* Atalho: "gospel" = musicas/gospel (como "manha"), se nao
       * houver pasta gospel/ na raiz com esse pool. A canonica e a
       * pasta resolvida, entao atalho e caminho completo dividem fila. */
      chave = buscarChaveNoMapa(pastas, "musicas/" + p);
      if (chave !== null) {
        pool = itensValidos(pastas[chave]);
        if (pool.length) return { pool: pool, canonica: chave.toLowerCase() };
      }
      chaveMus = buscarChaveNoMapa(objetoSeguro(grade && grade.musicas), p);
      if (chaveMus !== null) {
        return { pool: itensValidos(grade.musicas[chaveMus]),
                 canonica: "musicas/" + chaveMus.toLowerCase() };
      }
    }
    return { pool: [], canonica: pMin };
  }

  function poolPasta(grade, pasta) {
    return resolverPasta(grade, pasta).pool;
  }

  /* Pool do bloco automatico (config.js): pasta do bloco vazia usa as
   * outras musicas (declarado no manual) - diferente do passo de
   * evento, que pula. Bloco pode apontar para pasta nova tambem
   * ("gospel", "musicas/gospel", "louvores", qualquer caixa). */
  function resolverBloco(grade, pasta) {
    if (!pasta || (typeof pasta === "string" &&
        pasta.trim().toLowerCase() === "todas")) {
      return { pool: todasMusicas(grade), canonica: "todas" };
    }
    var resolvido = resolverPasta(grade, pasta);
    if (resolvido.pool.length) return resolvido;
    return { pool: todasMusicas(grade), canonica: "todas" };
  }

  function poolDoBloco(grade, pasta) {
    return resolverBloco(grade, pasta).pool;
  }

  function mapaArquivos(grade) {
    var cacheMapa = cacheDaGrade(grade);
    if (cacheMapa && cacheMapa.mapa) return cacheMapa.mapa;
    var mapa = Object.create(null);
    function registrar(item) {
      if (item && typeof item.arquivo === "string" && item.arquivo &&
          isFinite(item.duracao) && item.duracao > 0) {
        mapa[normalizarCaminho(item.arquivo)] = item;
      }
    }
    var arquivos = objetoSeguro(grade && grade.arquivos);
    Object.keys(arquivos).forEach(function (rel) {
      registrar(arquivos[rel]);
    });
    if (Object.keys(mapa).length) {
      if (cacheMapa) cacheMapa.mapa = mapa;
      return mapa;
    }
    todasMusicas(grade).forEach(registrar);
    /* Mesma lista sob varias chaves registra uma vez. */
    var listasRegistradas =
      (typeof WeakSet === "function") ? new WeakSet() : null;
    function registrarLista(lista) {
      if (listasRegistradas && lista && typeof lista === "object") {
        if (listasRegistradas.has(lista)) return;
        listasRegistradas.add(lista);
      }
      itensValidos(lista).forEach(registrar);
    }
    registrarLista(grade && grade.vinhetas);
    registrarLista(grade && grade.comerciais);
    var hc = objetoSeguro(grade && grade.horaCerta);
    registrar(hc.sinal);
    var horas = objetoSeguro(hc.horas);
    Object.keys(horas).forEach(function (k) { registrar(horas[k]); });
    var minutos = objetoSeguro(hc.minutos);
    Object.keys(minutos).forEach(function (k) { registrar(minutos[k]); });
    registrarLista(hc.outros);
    var pastas = objetoSeguro(grade && grade.pastas);
    Object.keys(pastas).forEach(function (p) {
      registrarLista(pastas[p]);
    });
    if (cacheMapa) cacheMapa.mapa = mapa;
    return mapa;
  }

  /* Arquivo especifico: proibido (backups/slides/...) nao toca nem
   * com grade plantada; caixa diferente casa com a grade. */
  function buscarArquivo(grade, arquivos, caminho) {
    var norm = normalizarCaminho(caminho);
    if (!norm) return null;
    if (TOPOS_PROIBIDOS_ARQUIVO.indexOf(topoDe(norm)) >= 0) return null;
    var item = buscarNoMapa(arquivos || {}, norm);
    if (item && typeof item.arquivo === "string" && item.arquivo &&
        isFinite(item.duracao) && item.duracao > 0) return item;
    return null;
  }

  function itemValido(item) {
    return (item && item.arquivo && isFinite(item.duracao) &&
      item.duracao > 0) ? item : null;
  }

  /* Hora certa HHMM (v3.0): minuto exato primeiro (0705, 1305 se
   * existir tem precedencia); sem arquivo 13-23, mapeia relogio 12h
   * (13:05 -> 0105, 12:05 -> 1205, 00:05 -> 0005); legado
   * hora-00..23 como reserva final. */
  function arquivoHoraCerta(grade, hora, minuto) {
    var hc = (grade && grade.horaCerta) || {};
    var minutos = objetoSeguro(hc.minutos);
    var h = ((Math.floor(Number(hora)) % 24) + 24) % 24;
    var m = Math.floor(Number(minuto));
    if (!isFinite(m) || m < 0 || m > 59) m = 0;
    var mm = (m < 10 ? "0" : "") + m;
    var hh = (h < 10 ? "0" : "") + h;
    var item = itemValido(minutos[hh + mm]);
    if (item) return item;
    var h12 = h % 12;
    if (h12 === 0 && h === 12) h12 = 12;
    var hh12 = (h12 < 10 ? "0" : "") + h12;
    item = itemValido(minutos[hh12 + mm]);
    if (item) return item;
    var horas = objetoSeguro(hc.horas);
    return itemValido(horas[hh] || horas[String(h)]);
  }

  /* Rotacao automatica de vinheta (v3.0): so MP3 direto em
   * vinhetas/ + vinhetas/padrao/**. Outras subpastas ficam fora
   * (evento/insercao). Filtra tambem grade antiga/plantada. */
  function ehVinhetaAutomatica(item) {
    var a = normalizarCaminho(item && item.arquivo).toLowerCase();
    if (a.indexOf("vinhetas/") !== 0) return false;
    var resto = a.slice("vinhetas/".length);
    return resto.indexOf("/") < 0 || resto.indexOf("padrao/") === 0;
  }
  function poolVinhetaAutomatica(grade) {
    var cacheVinheta = cacheDaGrade(grade);
    if (cacheVinheta && cacheVinheta.vinhetaAuto) {
      return cacheVinheta.vinhetaAuto;
    }
    var pool = itensValidos(grade && grade.vinhetas)
      .filter(ehVinhetaAutomatica);
    /* Grade plantada/incompleta: mescla tambem os pools de pasta
     * (padrao/total filtrado), sem duplicar arquivo (v3.0.1). */
    var pastas = objetoSeguro(grade && grade.pastas);
    var vistosVinheta = Object.create(null);
    pool.forEach(function (item) {
      vistosVinheta[item.arquivo.toLowerCase()] = true;
    });
    var listasVinheta =
      (typeof WeakSet === "function") ? new WeakSet() : null;
    if (listasVinheta && grade && Array.isArray(grade.vinhetas)) {
      listasVinheta.add(grade.vinhetas);
    }
    function juntarVinheta(lista) {
      if (listasVinheta && lista && typeof lista === "object") {
        if (listasVinheta.has(lista)) return;
        listasVinheta.add(lista);
      }
      itensValidos(lista).forEach(function (item) {
        var chaveArq = item.arquivo.toLowerCase();
        if (ehVinhetaAutomatica(item) && !vistosVinheta[chaveArq]) {
          vistosVinheta[chaveArq] = true;
          pool.push(item);
        }
      });
    }
    var chavePadrao = buscarChaveNoMapa(pastas, "vinhetas/padrao");
    if (chavePadrao !== null) juntarVinheta(pastas[chavePadrao]);
    var chaveTotal = buscarChaveNoMapa(pastas, "vinhetas");
    if (chaveTotal !== null) juntarVinheta(pastas[chaveTotal]);
    if (cacheVinheta) cacheVinheta.vinhetaAuto = pool;
    return pool;
  }

  /* Insercoes automaticas (v3.0): [{pasta, aCadaMusicas}] no config.
   * Regra invalida (tipo errado, aCada < 1, pasta proibida/vazia/
   * inexistente, duplicada) e ignorada sem matar o motor; o app
   * avisa no console nomeando o campo. */
  function normalizarInsercoes(config, grade) {
    var brutas = config && config.insercoesAutomaticas;
    if (!Array.isArray(brutas)) return [];
    var saida = [], vistas = Object.create(null);
    /* Teto igual ao app/Resumo (v3.0.9): primeiras INSERCOES_MAX
     * entradas; app/Resumo avisam nomeando o corte. */
    brutas.slice(0, INSERCOES_MAX).forEach(function (regra) {
      if (!regra || typeof regra !== "object" || Array.isArray(regra)) return;
      if (typeof regra.pasta !== "string" || !regra.pasta.trim()) return;
      if (typeof regra.aCadaMusicas !== "number" ||
          !isFinite(regra.aCadaMusicas) ||
          Math.floor(regra.aCadaMusicas) !== regra.aCadaMusicas) return;
      var aCada = regra.aCadaMusicas; /* inteiro >= 1, sem teto (v3.0.1) */
      if (aCada < 1) return;
      var resolvido = resolverPasta(grade, regra.pasta);
      if (!resolvido.pool.length) return;
      if (vistas[resolvido.canonica]) return;
      vistas[resolvido.canonica] = true;
      saida.push({
        pasta: normalizarPasta(regra.pasta),
        canonica: resolvido.canonica,
        aCadaMusicas: aCada,
        pool: resolvido.pool,
        contador: 0
      });
    });
    return saida;
  }

  function sinalHoraCerta(grade) {
    var hc = (grade && grade.horaCerta) || {};
    var s = hc.sinal;
    if (s && s.arquivo && isFinite(s.duracao) && s.duracao > 0) return s;
    return null;
  }

  /* ---------- opcoes v3.2.0: bloco > config > padrao ----------
   * Tipo errado nao mata nem liga em silencio: campo novo
   * so vale com o tipo certo (true/false de verdade,
   * numero de verdade, lista de verdade, texto da lista
   * de valores); invalido cai para o nivel seguinte e o
   * app avisa nomeando o campo. Acima do teto unificado
   * (TETOS, igual no app) corta no teto. Legado: sem
   * campo sinal*, o sinal segue horaCerta/horaCertaModo/
   * horaCertaJanelaSegundos (v3.1.7: horaCerta:false
   * desligava sinal+hora juntos). */
  /* v3.2.1: fracao em campo inteiro (15.9), texto ("quinze")
   * e true NAO convertem em silencio: invalido (null) cai
   * para o nivel seguinte/padrao e validarConfig nomeia.
   * Abaixo do minimo tambem e invalido (nao gruda no
   * minimo); acima do teto corta no teto (corte nomeado
   * em validarConfig/linha.diagnosticoConfig). */
  function numeroLimitado(valor, minimo, maximo, inteiro) {
    if (typeof valor !== "number" || !isFinite(valor)) return null;
    if (inteiro && Math.floor(valor) !== valor) return null;
    if (valor < minimo) return null;
    return valor > maximo ? maximo : valor;
  }
  function minutosDeLista(lista, minimo) {
    if (!Array.isArray(lista)) return null;
    var vistos = Object.create(null), saida = [];
    var limite = Math.min(lista.length, TETOS.minutosListaMax);
    for (var i = 0; i < limite; i++) {
      var m = lista[i];
      /* 15.9/"15"/true nao viram 15: entrada invalida fora,
       * nomeada em validarConfig. Duplicada deduplica. */
      if (typeof m !== "number" || !isFinite(m) ||
          Math.floor(m) !== m) continue;
      if (m < minimo || m > 59 || vistos[m]) continue;
      vistos[m] = true;
      saida.push(m);
    }
    /* Lista so com invalidos = campo invalido (nivel
     * seguinte/padrao, igual ao app); lista vazia e escolha
     * valida (sem marcas). */
    if (lista.length && !saida.length) return null;
    return saida.sort(function (a, b) { return a - b; });
  }
  function resolverOpcoes(config, bloco) {
    config = config || {};
    bloco = bloco || {};
    function primeiro(nome, validar) {
      var v = validar(bloco[nome]);
      if (v !== null && v !== undefined) return v;
      v = validar(config[nome]);
      if (v !== null && v !== undefined) return v;
      return null;
    }
    function booleano(v) { return typeof v === "boolean" ? v : null; }
    function modo(v) {
      return (v === "aguardar" || v === "cortar") ? v : null;
    }
    function numero(minimo, maximo, inteiro) {
      return function (v) {
        return numeroLimitado(v, minimo, maximo, inteiro);
      };
    }
    function minutos(minimo) {
      return function (v) { return minutosDeLista(v, minimo); };
    }
    /* Legado hora/comercial (v3.2.1): so true/false de
     * verdade manda. "false" em texto NAO liga nem desliga
     * em silencio: e invalido nomeado e vale o nivel
     * seguinte/padrao (bloco invalido nao inverte o
     * global). Ausente = ligado (v3.1.7). */
    function legadoLigado(nome) {
      if (typeof bloco[nome] === "boolean") return bloco[nome];
      if (typeof config[nome] === "boolean") return config[nome];
      return true;
    }
    var horaCerta = legadoLigado("horaCerta");
    var horaModo = primeiro("horaCertaModo", modo) || "aguardar";
    var horaJanela = primeiro("horaCertaJanelaSegundos",
      numero(0, TETOS.janelaSegundosMax, true));
    if (horaJanela === null) horaJanela = PADROES.horaCertaJanelaSegundos;
    var sinalExplicito = primeiro("sinal", booleano);
    var sinalModo = primeiro("sinalModo", modo);
    var sinalJanela = primeiro("sinalJanelaSegundos",
      numero(0, TETOS.janelaSegundosMax, true));
    var vinhetaPasta = primeiro("vinhetaPasta", function (v) {
      /* Acima do teto corta no teto (corte nomeado em
       * validarConfig), igual aos numeros; nao-texto e
       * invalido e cai para o nivel seguinte. */
      return typeof v === "string"
        ? cortarTexto(v, TETOS.vinhetaPastaMaxCaracteres) : null;
    });
    var ordem = primeiro("sinalHoraOrdem", function (v) {
      return (v === "sinal-hora" || v === "hora-sinal") ? v : null;
    });
    function comPadrao(valor, padrao) {
      return valor === null ? padrao : valor;
    }
    return {
      vinhetaACada: comPadrao(primeiro("vinhetaACada",
        numero(0, TETOS.vinhetaACadaMax, true)), PADROES.vinhetaACada),
      comerciais: legadoLigado("comerciais"),
      comerciaisMinutos: comPadrao(primeiro("comerciaisMinutos",
        minutos(0)), PADROES.comerciaisMinutos.slice()),
      comerciaisPorIntervalo: comPadrao(
        primeiro("comerciaisPorIntervalo",
          numero(1, TETOS.comerciaisPorIntervaloMax, true)),
        PADROES.comerciaisPorIntervalo),
      comerciaisModo: primeiro("comerciaisModo", modo) || "aguardar",
      janelaComercialSegundos: comPadrao(
        primeiro("janelaComercialSegundos",
          numero(0, TETOS.janelaSegundosMax, true)),
        PADROES.janelaComercialSegundos),
      sinal: sinalExplicito === null ? horaCerta : sinalExplicito,
      sinalMinutos: comPadrao(primeiro("sinalMinutos", minutos(0)),
        PADROES.sinalMinutos.slice()),
      sinalQuantidade: comPadrao(primeiro("sinalQuantidade",
        numero(0, TETOS.quantidadeSinalHoraMax, true)),
        PADROES.sinalQuantidade),
      sinalModo: sinalModo === null ? horaModo : sinalModo,
      sinalJanelaSegundos: sinalJanela === null
        ? horaJanela : sinalJanela,
      horaCerta: horaCerta,
      horaCertaMinutos: comPadrao(primeiro("horaCertaMinutos",
        minutos(0)), PADROES.horaCertaMinutos.slice()),
      horaCertaQuantidade: comPadrao(primeiro("horaCertaQuantidade",
        numero(0, TETOS.quantidadeSinalHoraMax, true)),
        PADROES.horaCertaQuantidade),
      horaCertaModo: horaModo,
      horaCertaJanelaSegundos: horaJanela,
      sinalHoraOrdem: ordem || PADROES.sinalHoraOrdem,
      supressaoSinalHoraMinutos: comPadrao(
        primeiro("supressaoSinalHoraMinutos",
          numero(0, TETOS.supressaoSinalHoraMinutosMax, true)),
        PADROES.supressaoSinalHoraMinutos),
      vinhetaPasta: vinhetaPasta === null ? "" : vinhetaPasta,
      espacamentoInsercaoVinhetaMusicas: comPadrao(
        primeiro("espacamentoInsercaoVinhetaMusicas",
          numero(0, TETOS.espacamentoInsercaoVinhetaMax, true)),
        PADROES.espacamentoInsercaoVinhetaMusicas),
      repeticaoMinimaMusicaMinutos: comPadrao(
        primeiro("repeticaoMinimaMusicaMinutos",
          numero(0, TETOS.repeticaoMinimaMinutosMax, true)),
        PADROES.repeticaoMinimaMusicaMinutos),
      repeticaoMinimaArtistaMinutos: comPadrao(
        primeiro("repeticaoMinimaArtistaMinutos",
          numero(0, TETOS.repeticaoMinimaMinutosMax, true)),
        PADROES.repeticaoMinimaArtistaMinutos),
      pastasNovasNaRotacao: comPadrao(
        primeiro("pastasNovasNaRotacao", booleano), false)
    };
  }

  /* Vinheta automatica: vinhetaPasta vazio = rotacao
   * padrao (vinhetas/ diretos + vinhetas/padrao/**);
   * pasta escolhida manda sozinha. Pasta escolhida
   * vazia/inexistente/proibida = vinheta automatica nao
   * toca (nunca cai para a padrao em silencio; o app
   * avisa nomeando config.vinhetaPasta). */
  function resolverVinheta(grade, pastaEscolhida) {
    if (!pastaEscolhida || !String(pastaEscolhida).trim()) {
      return { pool: poolVinhetaAutomatica(grade),
               canonica: "vinhetas/padrao", padrao: true };
    }
    var resolvido = resolverPasta(grade, pastaEscolhida);
    return { pool: resolvido.pool, canonica: resolvido.canonica,
             padrao: false };
  }

  /* Pastas novas de musica (v3.2.0, pastasNovasNaRotacao):
   * musicas/<nova> (com subpastas) e pasta nova da raiz
   * (com subpastas) entram na rotacao do bloco de
   * PERIODO. Fora, declaradas: chamadas (insercao
   * conhecida), comerciais, vinhetas, hora-certa e
   * proibidas; subpasta de OUTRO periodo nao entra;
   * subpasta do periodo atual entra (pool recursivo da
   * grade ja a traz; aqui tambem pelo nome). MP3 solto
   * na raiz nao e pasta nova: so entra em "todas".
   * Bloco de pasta custom/todas nao ganha pastas novas:
   * a pasta escolhida manda. */
  var TOPOS_NAO_MUSICA_NOVA = ["chamadas", "comerciais", "vinhetas",
    "hora-certa", "backups", ".git", "icons", "logo", "slides",
    "musicas"];
  function poolPastasNovas(grade, canonicaPeriodo) {
    var cacheNovas = cacheDaGrade(grade);
    if (cacheNovas && (canonicaPeriodo in cacheNovas.novas)) {
      return cacheNovas.novas[canonicaPeriodo];
    }
    var vistos = Object.create(null), saida = [];
    var listasJuntadas =
      (typeof WeakSet === "function") ? new WeakSet() : null;
    function juntar(lista) {
      if (listasJuntadas && lista && typeof lista === "object") {
        if (listasJuntadas.has(lista)) return;
        listasJuntadas.add(lista);
      }
      itensValidos(lista).forEach(function (item) {
        var chave = normalizarCaminho(item.arquivo).toLowerCase();
        if (!vistos[chave]) { vistos[chave] = true; saida.push(item); }
      });
    }
    var pastas = objetoSeguro(grade && grade.pastas);
    Object.keys(pastas).forEach(function (chave) {
      var norm = normalizarCaminho(chave).toLowerCase();
      if (!norm) return;
      if (norm.indexOf("musicas/") === 0) {
        var resto = norm.slice("musicas/".length);
        var nome = resto.split("/")[0];
        if (PASTAS.indexOf(nome) >= 0) {
          if (canonicaPeriodo === "musicas/" + nome &&
              resto.indexOf("/") >= 0) juntar(pastas[chave]);
          return;
        }
        juntar(pastas[chave]);
        return;
      }
      var topo = norm.split("/")[0];
      if (TOPOS_NAO_MUSICA_NOVA.indexOf(topo) >= 0) return;
      if (PASTAS.indexOf(topo) >= 0) return;
      juntar(pastas[chave]);
    });
    var musicas = objetoSeguro(grade && grade.musicas);
    Object.keys(musicas).forEach(function (nome) {
      if (PASTAS.indexOf(nome.toLowerCase()) < 0) {
        juntar(musicas[nome]);
      }
    });
    if (cacheNovas) cacheNovas.novas[canonicaPeriodo] = saida;
    return saida;
  }
  function resolverBlocoComOpcoes(grade, bloco, opcoes) {
    var base = resolverBloco(grade, bloco && bloco.pasta);
    var ehPeriodo = base.canonica.indexOf("musicas/") === 0 &&
      PASTAS.indexOf(base.canonica.slice("musicas/".length)) >= 0;
    if (!opcoes.pastasNovasNaRotacao || !ehPeriodo) {
      return { pool: base.pool, canonica: base.canonica,
               novasAplicadas: false, qtdNovas: 0 };
    }
    var novas = poolPastasNovas(grade, base.canonica);
    var vistos = Object.create(null), pool = base.pool.slice();
    pool.forEach(function (item) {
      vistos[normalizarCaminho(item.arquivo).toLowerCase()] = true;
    });
    var qtdNovas = 0;
    novas.forEach(function (item) {
      var chave = normalizarCaminho(item.arquivo).toLowerCase();
      if (!vistos[chave]) {
        vistos[chave] = true;
        pool.push(item);
        qtdNovas += 1;
      }
    });
    return { pool: pool, canonica: base.canonica,
             novasAplicadas: qtdNovas > 0, qtdNovas: qtdNovas };
  }

  /* Artista de "Artista - Musica.mp3" (nome do arquivo):
   * sem " - " = sem artista (null, nao agrupa todo mundo
   * num artista so). Caixa, acento e espacos nao
   * distinguem ("Jose Avila" = "JOSE AVILA" acentuado).
   * Prefixo de faixa nao e artista (v3.2.1):
   * "01 - Artista - Musica" = Artista; "01 - Musica"
   * (um separador so) = sem artista, sem falso artista
   * "01". Numero colado no nome ("3 Doors Down - X")
   * continua artista: prefixo exige separador apos o
   * numero E outro " - " depois. Ano nao e artista
   * (v3.2.2): "2020 - Artista - Musica" = Artista,
   * "(2020) Artista - Musica" = Artista, "2020 - Musica"
   * = sem artista (ano 19xx/20xx). */
  function artistaDoArquivo(arquivo) {
    var nome = normalizarCaminho(arquivo).split("/").pop() || "";
    nome = nome.replace(/\.[^.]*$/, "");
    var anoPrefixo = /^\s*\(?(?:19|20)\d{2}\)?\s*[-._]\s+/
      .exec(nome);
    if (anoPrefixo) {
      var restoAno = nome.slice(anoPrefixo[0].length);
      if (restoAno.indexOf(" - ") > 0) nome = restoAno;
      else return null; /* "2020 - Musica": so ano+titulo */
    } else {
      var anoColado = /^\s*\((?:19|20)\d{2}\)\s+/.exec(nome);
      if (anoColado) nome = nome.slice(anoColado[0].length);
    }
    var prefixo = /^\s*(?:faixa\s*)?\(?\d{1,3}\)?\s*[-._]\s+/i
      .exec(nome);
    if (prefixo) {
      var resto = nome.slice(prefixo[0].length);
      if (resto.indexOf(" - ") > 0) nome = resto;
      else if (/^\s*(?:faixa\s*)?\(?\d{1,3}\)?\s*[-._]\s+/i
          .test(nome) && nome.indexOf(" - ") ===
          nome.search(/\s-\s/)) {
        /* "01 - Musica": o unico separador e o do numero. */
        return null;
      }
    }
    var corte = nome.indexOf(" - ");
    if (corte <= 0) return null;
    var artista = nome.slice(0, corte).trim()
      .replace(/\s+/g, " ").toLowerCase();
    if (typeof artista.normalize === "function") {
      artista = artista.normalize("NFD")
        .replace(/[\u0300-\u036f]/g, "");
    }
    artista = artista.trim();
    if (/^\(?(?:19|20)\d{2}\)?$/.test(artista)) return null;
    return artista || null;
  }

  /* ---------- diagnostico de config nomeado (v3.2.1) ----------
   * Mesmo criterio do app/Resumo: campo invalido nomeado
   * (config.campo, config.blocos[i].campo,
   * programacao.eventos[i].passos[j].campo), sem converter
   * em silencio. invalidos = vale nivel seguinte/padrao
   * (ou entrada ignorada); cortes = acima do teto cortado
   * no teto. Consumivel pelo Resumo/previa via
   * validarConfig(config) e pela linha via
   * linha.diagnosticoConfig (nao enumeravel; JSON/hash da
   * linha nao mudam). Lista limitada (totais exatos):
   * config plantado com 1.000 blocos invalidos nao vira
   * diagnostico gigante. Corte do sanitizador
   * (blocos/insercoes acima de 1.000) o app ja avisa na
   * leitura; aqui o documento ja vem sanitizado. */
  var DIAGNOSTICO_CONFIG_MAX = 100;
  /* TABELA CANONICA de validacao (v3.2.2), a mesma do
   * Resumo/GUI (TABELA_CAMPOS_CONFIG_V322 no
   * Montar_Programacao.pyw) e do app: tipo errado, fracao
   * em campo inteiro e abaixo do minimo = invalido (vale
   * nivel seguinte/padrao, valor nomeado na acao); acima
   * do teto corta no teto nomeando, exceto
   * volumePadrao (numero 0..1, padrao 0.9) e
   * slidesSegundos (inteiro 1..3600, padrao 8), sem corte:
   * fora da faixa = invalido, vale o padrao. Minutos:
   * lista inteiros 0..59, primeiras 1.000 entradas,
   * invalida fora, duplicada deduplica, lista nao vazia
   * sem valido = invalida, vazia = sem marcas.
   * vinhetaPasta texto cortado em 1.000. Padroes em
   * PADROES (sinal/modo/janela seguem a hora certa por
   * legado). Exportada como TABELA_VALIDACAO. */
  var CAMPOS_GRADE_AUTOMATICA = [
    /* [nome, tipo, minimo, maximo] tipo: bool|enum|int|minutos|texto */
    ["vinhetaACada", "int", 0, 999],
    ["comerciais", "bool"],
    ["comerciaisMinutos", "minutos"],
    ["comerciaisPorIntervalo", "int", 1, 99],
    ["comerciaisModo", "enum", ["aguardar", "cortar"]],
    ["janelaComercialSegundos", "int", 0, 86400],
    ["sinal", "bool"],
    ["sinalMinutos", "minutos"],
    ["sinalQuantidade", "int", 0, 99],
    ["sinalModo", "enum", ["aguardar", "cortar"]],
    ["sinalJanelaSegundos", "int", 0, 86400],
    ["horaCerta", "bool"],
    ["horaCertaMinutos", "minutos"],
    ["horaCertaQuantidade", "int", 0, 99],
    ["horaCertaModo", "enum", ["aguardar", "cortar"]],
    ["horaCertaJanelaSegundos", "int", 0, 86400],
    ["sinalHoraOrdem", "enum", ["sinal-hora", "hora-sinal"]],
    ["supressaoSinalHoraMinutos", "int", 0, 1440],
    ["vinhetaPasta", "vinhetaPasta"],
    ["espacamentoInsercaoVinhetaMusicas", "int", 0, 999],
    ["repeticaoMinimaMusicaMinutos", "int", 0, 10080],
    ["repeticaoMinimaArtistaMinutos", "int", 0, 10080],
    ["pastasNovasNaRotacao", "bool"]
  ];
  function tipoDoValor(v) {
    if (v === null) return "null";
    if (Array.isArray(v)) return "lista";
    return typeof v;
  }
  function validarConfigInterno(config) {
    config = objetoSeguro(config);
    var invalidos = [], cortes = [];
    var totalInvalidos = 0, totalCortes = 0;
    function invalido(campo, esperado, acao) {
      totalInvalidos += 1;
      if (invalidos.length < DIAGNOSTICO_CONFIG_MAX) {
        invalidos.push({ campo: campo, esperado: esperado,
          acao: acao || "vale o nivel seguinte/padrao" });
      }
    }
    function corte(campo, esperado, acao) {
      totalCortes += 1;
      if (cortes.length < DIAGNOSTICO_CONFIG_MAX) {
        cortes.push({ campo: campo, esperado: esperado,
          acao: acao });
      }
    }
    function textoValorQueVale(valor) {
      if (Array.isArray(valor)) {
        return "[" + valor.join(", ") + "]";
      }
      if (typeof valor === "string") {
        return "\"" + cortarTexto(valor, 80) + "\"";
      }
      return String(valor);
    }
    function validarCampo(obj, campoBase, spec, opcoes) {
      var nome = spec[0], tipo = spec[1];
      var v = obj[nome];
      if (v === undefined) return;
      var campo = campoBase + "." + nome;
      /* Valor que vale nomeado igual ao Resumo (v3.2.2):
       * opcoes = resolverOpcoes do nivel (bloco/config). */
      var acaoVale = opcoes && nome in opcoes
        ? "vale " + textoValorQueVale(opcoes[nome])
        : "vale o nivel seguinte/padrao";
      if (tipo === "bool") {
        if (typeof v !== "boolean") {
          invalido(campo, "true ou false (recebido " +
            tipoDoValor(v) + (typeof v === "string"
              ? " \"" + cortarTexto(v, 20) + "\"" : "") + ")",
            acaoVale);
        }
      } else if (tipo === "enum") {
        if (spec[2].indexOf(v) < 0) {
          invalido(campo, spec[2].map(function (x) {
            return "\"" + x + "\"";
          }).join(" ou "), acaoVale);
        }
      } else if (tipo === "int") {
        if (typeof v !== "number" || !isFinite(v) ||
            Math.floor(v) !== v || v < spec[2]) {
          invalido(campo, "numero inteiro entre " + spec[2] +
            " e " + spec[3] + " (recebido " +
            (typeof v === "number" ? String(v)
              : tipoDoValor(v)) + ")", acaoVale);
        } else if (v > spec[3]) {
          corte(campo, "numero inteiro entre " + spec[2] +
            " e " + spec[3],
            "cortado no teto " + spec[3]);
        }
      } else if (tipo === "minutos") {
        if (!Array.isArray(v)) {
          invalido(campo, "lista de minutos de 0 a 59",
            acaoVale);
          return;
        }
        if (v.length > TETOS.minutosListaMax) {
          corte(campo, "lista de ate " +
            TETOS.minutosListaMax + " minutos",
            "valem as primeiras " + TETOS.minutosListaMax +
            " entradas, resto ignorado");
        }
        var invalidas = 0, validas = 0;
        var limite = Math.min(v.length, TETOS.minutosListaMax);
        for (var i = 0; i < limite; i++) {
          var m = v[i];
          if (typeof m === "number" && isFinite(m) &&
              Math.floor(m) === m && m >= 0 && m <= 59) {
            validas += 1;
          } else invalidas += 1;
        }
        if (invalidas) {
          invalido(campo, "lista de minutos inteiros de 0 a 59 (" +
            invalidas + " entrada(s) invalida(s))",
            validas
              ? "entradas invalidas ignoradas; " + acaoVale
              : acaoVale);
        }
      } else if (tipo === "vinhetaPasta") {
        if (typeof v !== "string") {
          invalido(campo, "nome da pasta em texto", acaoVale);
        } else if (v.length > TETOS.vinhetaPastaMaxCaracteres) {
          corte(campo, "nome da pasta em texto (ate " +
            TETOS.vinhetaPastaMaxCaracteres + " caracteres)",
            "cortado em " + TETOS.vinhetaPastaMaxCaracteres +
            " caracteres");
        }
      }
    }
    var opcoesGerais = resolverOpcoes(config, null);
    CAMPOS_GRADE_AUTOMATICA.forEach(function (spec) {
      validarCampo(config, "config", spec, opcoesGerais);
    });
    [["nome", "texto"], ["slogan", "texto"],
     ["fusoRadio", "texto"]].forEach(function (spec) {
      var v = config[spec[0]];
      if (v !== undefined && typeof v !== "string") {
        invalido("config." + spec[0], "texto",
          "vale " + (spec[0] === "nome" ? "\"Sua Radio\""
            : spec[0] === "fusoRadio"
              ? FUSO_RADIO_PADRAO : "\"\""));
      }
    });
    if (typeof config.fusoRadio === "string" &&
        config.fusoRadio && !fusoRadioValido(config.fusoRadio)) {
      invalido("config.fusoRadio", "fuso IANA (ex.: " +
        "America/Fortaleza)", "vale o padrao " +
        FUSO_RADIO_PADRAO);
    }
    ["mostrarNomeSlogan", "autoplay"].forEach(function (nome) {
      if (config[nome] !== undefined &&
          typeof config[nome] !== "boolean") {
        invalido("config." + nome, "true ou false",
          "vale false");
      }
    });
    if (config.volumePadrao !== undefined &&
        (typeof config.volumePadrao !== "number" ||
         !isFinite(config.volumePadrao) ||
         config.volumePadrao < 0 || config.volumePadrao > 1)) {
      invalido("config.volumePadrao", "numero entre 0 e 1",
        "vale 0.9");
    }
    if (config.slidesSegundos !== undefined &&
        (typeof config.slidesSegundos !== "number" ||
         !isFinite(config.slidesSegundos) ||
         Math.floor(config.slidesSegundos) !==
           config.slidesSegundos ||
         config.slidesSegundos < 1 ||
         config.slidesSegundos > 3600)) {
      invalido("config.slidesSegundos",
        "numero inteiro entre 1 e 3600", "vale 8");
    }
    var cores = objetoSeguro(config.cores);
    Object.keys(cores).forEach(function (chave) {
      if (typeof cores[chave] !== "string") {
        invalido("config.cores." + chave, "cor em texto");
      }
    });
    var redes = objetoSeguro(config.redes);
    Object.keys(redes).forEach(function (chave) {
      var v = redes[chave];
      if (typeof v !== "string") {
        invalido("config.redes." + chave, "link em texto");
      } else if (v.trim() &&
          !/^(https?|mailto|tel):/i.test(v.trim())) {
        invalido("config.redes." + chave,
          "link http/https/mailto/tel",
          "botao nao aparece");
      }
    });
    var blocos = Array.isArray(config.blocos)
      ? config.blocos.slice(0, BLOCOS_MAX) : [];
    blocos.forEach(function (bloco, i) {
      if (!bloco || typeof bloco !== "object" ||
          Array.isArray(bloco)) {
        invalido("config.blocos[" + i + "]", "objeto { ... }",
          "bloco ignorado");
        return;
      }
      var base = "config.blocos[" + i + "]";
      var opcoesBloco = resolverOpcoes(config, bloco);
      CAMPOS_GRADE_AUTOMATICA.forEach(function (spec) {
        validarCampo(bloco, base, spec, opcoesBloco);
      });
      ["nome", "pasta"].forEach(function (nome) {
        if (bloco[nome] !== undefined &&
            typeof bloco[nome] !== "string") {
          invalido(base + "." + nome, "texto");
        }
      });
      [["inicio", false], ["fim", true]].forEach(function (par) {
        var v = bloco[par[0]];
        if (v === undefined) return;
        var m = typeof v === "string"
          ? /^(\d{1,2}):(\d{2})$/.exec(v.trim()) : null;
        var okHorario = !!m && parseInt(m[2], 10) <= 59 &&
          (parseInt(m[1], 10) < 24 ||
            (par[1] && parseInt(m[1], 10) === 24 &&
             parseInt(m[2], 10) === 0));
        if (!okHorario) {
          invalido(base + "." + par[0], "horario \"HH:MM\"");
        }
      });
    });
    var insercoes = Array.isArray(config.insercoesAutomaticas)
      ? config.insercoesAutomaticas.slice(0, INSERCOES_MAX) : [];
    insercoes.forEach(function (regra, i) {
      var base = "config.insercoesAutomaticas[" + i + "]";
      if (!regra || typeof regra !== "object" ||
          Array.isArray(regra)) {
        invalido(base, "objeto com pasta e aCadaMusicas",
          "regra ignorada");
        return;
      }
      if (typeof regra.pasta !== "string" ||
          !regra.pasta.trim()) {
        invalido(base + ".pasta", "nome da pasta em texto",
          "regra ignorada");
      }
      if (typeof regra.aCadaMusicas !== "number" ||
          !isFinite(regra.aCadaMusicas) ||
          Math.floor(regra.aCadaMusicas) !==
            regra.aCadaMusicas || regra.aCadaMusicas < 1) {
        invalido(base + ".aCadaMusicas",
          "numero inteiro >= 1", "regra ignorada");
      }
    });
    var eventos = [];
    if (Array.isArray(config.eventos)) eventos = config.eventos;
    else if (config.programacao &&
        Array.isArray(config.programacao.eventos)) {
      eventos = config.programacao.eventos;
    }
    eventos.slice(0, EVENTOS_MAX).forEach(function (ev, i) {
      var base = "programacao.eventos[" + i + "]";
      if (!ev || typeof ev !== "object" || Array.isArray(ev)) {
        invalido(base, "objeto de evento", "evento ignorado");
        return;
      }
      if (ev.ativo !== undefined &&
          typeof ev.ativo !== "boolean") {
        invalido(base + ".ativo", "true ou false",
          "vale ativo (padrao)");
      }
      if (ev.inicioModo !== undefined &&
          ev.inicioModo !== "cortar" &&
          ev.inicioModo !== "aguardar") {
        invalido(base + ".inicioModo",
          "\"cortar\" ou \"aguardar\"", "vale \"cortar\"");
      }
      if (ev.janelaSegundos !== undefined) {
        var j = ev.janelaSegundos;
        if (typeof j !== "number" || !isFinite(j) ||
            Math.floor(j) !== j || j < 0) {
          invalido(base + ".janelaSegundos",
            "numero inteiro entre 0 e " +
            TETOS.janelaSegundosMax, "vale 180");
        } else if (j > TETOS.janelaSegundosMax) {
          corte(base + ".janelaSegundos",
            "numero inteiro entre 0 e " +
            TETOS.janelaSegundosMax,
            "cortado no teto " + TETOS.janelaSegundosMax);
        }
      }
      var passos = Array.isArray(ev.passos) ? ev.passos : [];
      passos.slice(0, PASSOS_MAX_POR_EVENTO)
        .forEach(function (passo, j2) {
          var basePasso = base + ".passos[" + j2 + "]";
          if (!passo || typeof passo !== "object" ||
              Array.isArray(passo)) {
            invalido(basePasso, "objeto de passo",
              "passo ignorado");
            return;
          }
          if (TIPOS_PASSO.indexOf(passo.tipo) < 0) {
            invalido(basePasso + ".tipo",
              TIPOS_PASSO.join("/"), "passo ignorado");
          }
          if (passo.quantidade !== undefined) {
            var q = passo.quantidade;
            if (typeof q !== "number" || !isFinite(q) ||
                Math.floor(q) !== q || q < 1) {
              invalido(basePasso + ".quantidade",
                "numero inteiro entre 1 e 999", "vale 1");
            } else if (q > 999) {
              corte(basePasso + ".quantidade",
                "numero inteiro entre 1 e 999",
                "cortado no teto 999");
            }
          }
          if (passo.ateProximoEvento !== undefined &&
              typeof passo.ateProximoEvento !== "boolean") {
            invalido(basePasso + ".ateProximoEvento",
              "true ou false", "vale false");
          }
          ["pasta", "arquivo"].forEach(function (nome) {
            var v = passo[nome];
            if (v !== undefined &&
                (typeof v !== "string" || v.length > 1000)) {
              invalido(basePasso + "." + nome,
                "texto de ate 1000 caracteres",
                "passo sem " + nome + " (nao casa com a grade)");
            }
          });
        });
    });
    return {
      invalidos: invalidos, cortes: cortes,
      totalInvalidos: totalInvalidos, totalCortes: totalCortes
    };
  }

  /* Repeticao minima efetiva por bloco (v3.2.1), para o
   * Resumo/previa nomearem a sobrescrita sem recalcular:
   * valor que o motor usa naquele bloco + fonte
   * (bloco/config/padrao). Bloco invalido nao sobrescreve:
   * fonte cai para config/padrao, igual a resolverOpcoes. */
  function fonteRepeticao(config, bloco, nome) {
    function valido(v) {
      return typeof v === "number" && isFinite(v) &&
        Math.floor(v) === v && v >= 0;
    }
    if (bloco && valido(bloco[nome])) return "bloco";
    if (valido(config && config[nome])) return "config";
    return "padrao";
  }
  function opcoesRepeticaoPorBlocoInterno(config) {
    config = objetoSeguro(config);
    var blocos = Array.isArray(config.blocos)
      ? config.blocos.slice(0, BLOCOS_MAX) : [];
    return blocos.map(function (bloco, i) {
      var b = (bloco && typeof bloco === "object" &&
        !Array.isArray(bloco)) ? bloco : {};
      var opcoes = resolverOpcoes(config, b);
      return {
        indice: i,
        nome: typeof b.nome === "string"
          ? cortarTexto(b.nome, 200) : "",
        inicio: typeof b.inicio === "string" ? b.inicio : "",
        fim: typeof b.fim === "string" ? b.fim : "",
        dias: diasUnicos(b.dias),
        repeticaoMinimaMusicaMinutos:
          opcoes.repeticaoMinimaMusicaMinutos,
        repeticaoMinimaArtistaMinutos:
          opcoes.repeticaoMinimaArtistaMinutos,
        fonteMusica: fonteRepeticao(config, b,
          "repeticaoMinimaMusicaMinutos"),
        fonteArtista: fonteRepeticao(config, b,
          "repeticaoMinimaArtistaMinutos")
      };
    });
  }

  /* ---------- eventos programados ---------- */

  var TIPOS_PASSO = ["pasta", "arquivo", "sinal", "hora-certa", "vinheta", "comercial"];

  function eventosBrutos(config, grade) {
    if (config && config.eventos) return config.eventos;
    if (config && config.programacao && config.programacao.eventos) {
      return config.programacao.eventos;
    }
    if (grade && grade.programacao && grade.programacao.eventos) {
      return grade.programacao.eventos;
    }
    return [];
  }

  function normalizarPasso(passo) {
    if (!passo || TIPOS_PASSO.indexOf(passo.tipo) < 0) return null;
    /* quantidade: inteiro de verdade (2.9/true/"3" nao
     * convertem; invalido = 1 nomeado em validarConfig;
     * acima de 999 corta no teto nomeado). */
    var qtd = (typeof passo.quantidade === "number" &&
        isFinite(passo.quantidade) &&
        Math.floor(passo.quantidade) === passo.quantidade &&
        passo.quantidade >= 1)
      ? Math.min(passo.quantidade, 999) : 1;
    return {
      tipo: passo.tipo,
      /* Pasta/arquivo plantado gigante (>1.000) nao casa com
       * nada da grade e nao e normalizado/copiado sem teto
       * (v3.1.5); caminho normal nao muda. */
      pasta: (typeof passo.pasta === "string" &&
              passo.pasta.length <= 1000)
        ? normalizarPasta(passo.pasta) : "",
      arquivo: (typeof passo.arquivo === "string" &&
                passo.arquivo.length <= 1000)
        ? normalizarCaminho(passo.arquivo) : "",
      quantidade: qtd,
      /* "false" em texto nao liga: so true de verdade. */
      ateProximoEvento: passo.ateProximoEvento === true &&
        (passo.tipo === "pasta" || passo.tipo === "vinheta" ||
         passo.tipo === "comercial")
    };
  }

  /* Eventos ativos do dia, ordenados por horario. Invalido e ignorado
   * aqui (a ferramenta recusa salvar invalido nomeando o passo).
   * Teto agregado (v3.1.3; inativos fora do teto na
   * v3.1.5): valem os primeiros EVENTOS_MAX eventos ATIVOS
   * DO DIA e PASSOS_TOTAL_MAX passos ativos no total (no
   * maximo PASSOS_MAX_POR_EVENTO por evento), mesmo com
   * documento marcado/conhecido que nao passou pelo
   * sanitizador. Inativo, dia errado e horario invalido
   * sao pulados em varredura O(n) sem consumir teto: ativo
   * depois deles continua valendo. Omitido contado em
   * saida.corteAgregado (nao enumeravel) e so ativo/passo
   * ativo, para o app avisar nomeando o total. Nome
   * limitado a 200 caracteres sem copiar o nome gigante
   * inteiro: nao repete em cada item da linha. Linha
   * normal nao muda. */
  function eventosDoDia(config, grade, ano, mes, dia) {
    var hoje = diaDaSemana(ano, mes, dia);
    var saida = [];
    var brutos = eventosBrutos(config, grade);
    var lista = Array.isArray(brutos) ? brutos : [];
    var eventosOmitidos = 0;
    var passosOmitidos = 0;
    var passosRestantes = PASSOS_TOTAL_MAX;
    var ativosDoDia = 0;
    lista.forEach(function (ev) {
      if (!ev || typeof ev !== "object" || ev.ativo === false) return;
      if (typeof ev.horario !== "string" ||
          ev.horario.length > 32) return;
      var m = /^(\d{1,2}):(\d{2})$/.exec(ev.horario.trim());
      if (!m) return;
      var hora = parseInt(m[1], 10), minuto = parseInt(m[2], 10);
      if (hora > 23 || minuto > 59) return;
      /* dias ja vem deduplicado do sanitizador; mascara +
       * unicos aqui tambem protegem documento marcado com
       * dias gigante (sem indexOf nem slice da lista toda). */
      var dias = diasUnicos(ev.dias);
      if (!(mascaraDias(dias) & (1 << hoje))) return;
      var passosBrutos = Array.isArray(ev.passos) ? ev.passos : [];
      ativosDoDia += 1;
      if (ativosDoDia > EVENTOS_MAX) {
        eventosOmitidos += 1;
        passosOmitidos += Math.min(passosBrutos.length,
          PASSOS_MAX_POR_EVENTO);
        return;
      }
      var tetoPassos = Math.min(PASSOS_MAX_POR_EVENTO, passosRestantes);
      if (passosBrutos.length > tetoPassos) {
        passosOmitidos += passosBrutos.length - tetoPassos;
      }
      if (tetoPassos <= 0) { eventosOmitidos += 1; return; }
      var passos = passosBrutos.slice(0, tetoPassos)
        .map(normalizarPasso)
        .filter(function (p) { return !!p; });
      if (!passos.length) return;
      passosRestantes -= passos.length;
      /* janelaSegundos: inteiro 0-86400 (acima corta no
       * teto; fracao/texto/true = 180 nomeado). */
      var janela = (typeof ev.janelaSegundos === "number" &&
          isFinite(ev.janelaSegundos) &&
          Math.floor(ev.janelaSegundos) === ev.janelaSegundos &&
          ev.janelaSegundos >= 0)
        ? Math.min(ev.janelaSegundos, TETOS.janelaSegundosMax)
        : NaN;
      var nomeBruto = typeof ev.nome === "string" ? ev.nome : "";
      var inicioNome = nomeBruto.search(/\S/);
      var nomeEvento = inicioNome < 0 ? "Evento"
        : cortarTexto(nomeBruto.slice(inicioNome, inicioNome + 200),
            200).replace(/\s+$/, "") || "Evento";
      saida.push({
        nome: nomeEvento,
        horario: (hora < 10 ? "0" : "") + hora + ":" + (minuto < 10 ? "0" : "") + minuto,
        inicioSeg: hora * 3600 + minuto * 60,
        dias: dias,
        inicioModo: ev.inicioModo === "aguardar" ? "aguardar" : "cortar",
        janelaSegundos: isFinite(janela) && janela >= 0 ? janela : 180,
        passos: passos
      });
    });
    saida.sort(function (a, b) {
      return a.inicioSeg - b.inicioSeg || (a.nome < b.nome ? -1 : 1);
    });
    if (eventosOmitidos || passosOmitidos) {
      Object.defineProperty(saida, "corteAgregado", {
        value: { eventosOmitidos: eventosOmitidos,
                 passosOmitidos: passosOmitidos },
        enumerable: false
      });
    }
    return saida;
  }

  /* Classificacao sem diferenciar caixa: a ferramenta grava a caixa
   * real da pasta no Windows ("Comerciais", "VINHETAS"). */
  function passoEhComercial(passo) {
    if (passo.tipo === "comercial") return true;
    if (passo.tipo === "pasta") {
      var p = normalizarPasta(passo.pasta).toLowerCase();
      return p === "comerciais" || p.indexOf("comerciais/") === 0;
    }
    return passo.tipo === "arquivo" &&
      normalizarCaminho(passo.arquivo).toLowerCase()
        .indexOf("comerciais/") === 0;
  }

  /* Sinal/hora explicito: passo proprio OU arquivo especifico de
   * hora-certa/ (v2.0) - igual a comerciais/* suprimindo a marca e
   * vinhetas/* zerando o contador. So suprime se o arquivo existe
   * na grade (vai tocar de verdade): arquivo faltando e pulado e
   * nao pode apagar a hora automatica. Qualquer caixa/caminho
   * normalizado ("HORA-CERTA/Hora-07.MP3", "./hora-certa//..."). */
  /* Tipo de supressao do passo (v3.2.2, independencia
   * sinal x fala): passo "sinal" suprime so a marca de
   * SINAL, passo "hora-certa" so a marca de FALA,
   * arquivo hora-certa/Hora.mp3|sinal* so sinal, arquivo
   * de fala (HHMM/hora-HH) so fala. Antes qualquer um
   * suprimia os dois tipos (passo so de sinal apagava a
   * fala automatica e vice-versa). Evento com os dois
   * passos suprime um de cada, como o modelo 07:05.
   * So suprime passo que TOCA (arquivo existe na grade). */
  function tipoSupressaoPasso(passo, grade, arquivos, ev) {
    if (passo.tipo === "sinal") {
      var hcSinal = objetoSeguro(grade && grade.horaCerta);
      return itemValido(hcSinal.sinal) ? "sinal" : null;
    }
    if (passo.tipo === "hora-certa") {
      if (!ev || !isFinite(ev.inicioSeg)) return null;
      return arquivoHoraCerta(grade,
        Math.floor(ev.inicioSeg / 3600),
        Math.floor((ev.inicioSeg % 3600) / 60))
        ? "hora" : null;
    }
    if (passo.tipo !== "arquivo") return null;
    var a = normalizarCaminho(passo.arquivo).toLowerCase();
    if (a.indexOf("hora-certa/") !== 0) return null;
    if (!buscarArquivo(grade, arquivos, passo.arquivo)) {
      return null;
    }
    var nomeArq = a.slice("hora-certa/".length);
    if (nomeArq === "hora.mp3" ||
        nomeArq.indexOf("sinal") === 0) return "sinal";
    return "hora";
  }

  function tipoDoArquivo(arquivo) {
    var a = normalizarCaminho(arquivo).toLowerCase();
    if (a.indexOf("vinhetas/") === 0) return "vinheta";
    if (a.indexOf("comerciais/") === 0) return "comercial";
    if (a === "hora-certa/hora.mp3" || a.indexOf("hora-certa/sinal") === 0) {
      return "sinal-hora";
    }
    if (a.indexOf("hora-certa/") === 0) return "hora-certa";
    return "musica";
  }

  /* Subpasta tambem classifica: passo pasta comerciais/sub e
   * comercial (suprime a marca automatica) e vinhetas/sub e vinheta
   * (zera o contador), em qualquer caixa - igual ao arquivo dentro
   * delas. Sem isso o passo tocava como "musica" e duplicava colado. */
  function tipoDaPasta(pasta) {
    var p = normalizarPasta(pasta).toLowerCase();
    if (p === "vinhetas" || p.indexOf("vinhetas/") === 0) return "vinheta";
    if (p === "comerciais" || p.indexOf("comerciais/") === 0) {
      return "comercial";
    }
    return "musica";
  }

  /* Pasta de preenchimento apos a sequencia: ultima pasta de MUSICA da
   * sequencia; sem ela, null = pasta do bloco vigente. */
  function pastaPreenchimentoDe(evento) {
    var achada = null;
    evento.passos.forEach(function (passo) {
      if (passo.tipo === "pasta" && tipoDaPasta(passo.pasta) === "musica") {
        achada = passo.pasta;
      }
    });
    return achada;
  }

  /* ---------- linha do tempo do dia ---------- */

  function construirLinhaDoTempo(config, grade, ano, mes, dia, interno) {
    config = config || {};
    grade = grade || {};
    var dataISO = ano + "-" + (mes < 10 ? "0" : "") + mes + "-" + (dia < 10 ? "0" : "") + dia;
    if (!todasMusicas(grade).length) return []; /* grade vazia: app avisa */

    var filas = Object.create(null);
    function fila(chave, itens) {
      if (!filas[chave]) filas[chave] = criarFila(itens, dataISO + "|" + chave);
      return filas[chave];
    }
    var poolVinhetasAuto = poolVinhetaAutomatica(grade);
    var filaVinhetas = fila("vinhetas", poolVinhetasAuto);
    /* Vinheta da pasta escolhida (v3.2.0): fila propria por
     * pasta canonica; padrao mantem a fila/semente v3.1.7. */
    var vinhetasPorPasta = Object.create(null);
    function vinhetaResolvida(opcoes) {
      var resolvida = resolverVinheta(grade, opcoes.vinhetaPasta);
      if (resolvida.padrao) {
        return { pool: resolvida.pool, canonica: resolvida.canonica,
                 padrao: true, fila: filaVinhetas };
      }
      if (!vinhetasPorPasta[resolvida.canonica]) {
        vinhetasPorPasta[resolvida.canonica] = {
          pool: resolvida.pool, canonica: resolvida.canonica,
          padrao: false,
          fila: fila("vinhetas|pasta|" + resolvida.canonica,
            resolvida.pool)
        };
      }
      return vinhetasPorPasta[resolvida.canonica];
    }
    var filaComerciais = fila("comerciais", itensValidos(grade.comerciais));
    var arquivos = mapaArquivos(grade);
    var insercoes = normalizarInsercoes(config, grade);
    var musicasDesdeInsercao = 9999; /* espacamento minimo entre insercoes */
    /* Pai/filho = mesma FAMILIA (v3.0.2): chamadas e chamadas/sub
     * suprimem/zeram a insercao uma da outra; base/passo de uma nao
     * gera insercao da outra colada nem durante a base. */
    function mesmaFamilia(a, b) {
      if (!a || !b) return false;
      return a === b || a.indexOf(b + "/") === 0 ||
        b.indexOf(a + "/") === 0;
    }
    function contarMusicaInsercoes(excetoCanonica) {
      /* v3.0.1 (M1) + v3.0.2 familia: item da base/preenchimento da
       * mesma pasta OU familia de uma insercao nao conta para ela
       * (contador zerado durante a base e na saida; cadencia
       * pos-base = N musicas). Outras pastas contam normalmente. */
      insercoes.forEach(function (ins) {
        if (!mesmaFamilia(ins.canonica, excetoCanonica)) {
          ins.contador += 1;
        }
      });
      musicasDesdeInsercao += 1;
    }
    function zerarInsercaoCanonica(canonica) {
      insercoes.forEach(function (ins) {
        if (mesmaFamilia(ins.canonica, canonica)) ins.contador = 0;
      });
    }
    /* Zero EXATO (v3.0.4): automatico zera so a insercao da mesma
     * pasta - vinheta automatica NAO pode zerar insercao de
     * vinhetas/educativos (filha de vinhetas), senao ela nunca
     * alcanca a cadencia. */
    function zerarInsercaoExata(canonica) {
      insercoes.forEach(function (ins) {
        if (ins.canonica === canonica) ins.contador = 0;
      });
    }
    function zerarInsercaoArquivo(arquivo) {
      var a = normalizarCaminho(arquivo).toLowerCase();
      var pastaArq = a.indexOf("/") >= 0
        ? a.slice(0, a.lastIndexOf("/")) : "";
      insercoes.forEach(function (ins) {
        if (a.indexOf(ins.canonica + "/") === 0 ||
            mesmaFamilia(ins.canonica, pastaArq)) ins.contador = 0;
      });
    }

    /* Fila compartilhada pela pasta CANONICA resolvida: passo
     * explicito, preenchimento e bloco da mesma pasta (qualquer caixa
     * ou atalho: "Musicas/Manha", "musicas/manha", "gospel",
     * "musicas/gospel") dividem a fila e nao repetem a mesma musica
     * colada. A chave preserva as sementes da v1.3 no caminho normal
     * ("musicas|manha", "musicas|todas"): linha sem eventos identica. */
    function filaDaPasta(canonica, pool) {
      if (canonica === "vinhetas") {
        /* Passo pasta "vinhetas" explicito = pool recursivo TOTAL,
         * fila propria (diferente da rotacao padrao do passo vinheta). */
        return fila("vinhetas|total", pool);
      }
      if (canonica === "comerciais") {
        return filaComerciais.tamanho ? filaComerciais : fila("comerciais|pastas", pool);
      }
      if (canonica === "todas") return fila("musicas|todas", pool);
      if (canonica.indexOf("musicas/") === 0) {
        return fila("musicas|" + canonica.slice("musicas/".length), pool);
      }
      return fila("pasta|" + canonica, pool);
    }

    /* Ultimo arquivo que tocou (qualquer tipo): sorteio de fila nunca
     * repete colado o arquivo explicito que acabou de tocar. */
    var ultimoArquivoTocada = null;
    function proximoSemColada(filaObj, pool) {
      var item = filaObj.proximo();
      if (!item || !pool || pool.length < 2 || !ultimoArquivoTocada) {
        return item;
      }
      var tentativas = 0;
      while (item &&
             normalizarCaminho(item.arquivo).toLowerCase() ===
               ultimoArquivoTocada &&
             tentativas < pool.length) {
        var seguinte = filaObj.proximo();
        tentativas += 1;
        if (!seguinte) break;
        item = seguinte;
      }
      return item;
    }

    /* ----- repeticao minima musica/artista (v3.2.0) -----
     * Deterministica e sincronizada: a escolha sai da
     * mesma linha do dia (fuso da radio) para todos.
     * Vale para a musica automatica/preenchimento; passo
     * explicito de evento toca o que Jose programou, mas
     * entra no historico para o automatico nao colar
     * repeticao logo depois. Sem candidato elegivel nos
     * primeiros repeticaoCandidatosMax da fila, RELAXA
     * (toca o de maior folga, sem buraco/travar) e conta
     * em linha.diagnosticoRepeticao (nao enumeravel,
     * mesmo canal do corteAgregado: Resumo/previa leem
     * relaxamentos + exemplos; app avisa 1x por dia).
     * Ontem entra no historico (linha de ontem sem
     * recursao) para a virada do dia nao repetir colado;
     * custo: ate 7 linhas (ancora abaixo). */
    var historicoArquivo = Object.create(null);
    var historicoArtista = Object.create(null);
    var repeticaoMaxMusica = 0, repeticaoMaxArtista = 0;
    (function () {
      var geral = resolverOpcoes(config, null);
      repeticaoMaxMusica = geral.repeticaoMinimaMusicaMinutos;
      repeticaoMaxArtista = geral.repeticaoMinimaArtistaMinutos;
      var blocosRep = Array.isArray(config.blocos)
        ? config.blocos.slice(0, BLOCOS_MAX) : [];
      blocosRep.forEach(function (b) {
        if (!b || typeof b !== "object") return;
        var o = resolverOpcoes(config, b);
        if (o.repeticaoMinimaMusicaMinutos > repeticaoMaxMusica) {
          repeticaoMaxMusica = o.repeticaoMinimaMusicaMinutos;
        }
        if (o.repeticaoMinimaArtistaMinutos > repeticaoMaxArtista) {
          repeticaoMaxArtista = o.repeticaoMinimaArtistaMinutos;
        }
      });
    })();
    var repeticaoLigada = repeticaoMaxMusica > 0 ||
      repeticaoMaxArtista > 0;
    var diagnosticoRepeticao = {
      relaxamentos: 0, exemplos: [],
      repeticaoMinimaMusicaMinutos: repeticaoMaxMusica,
      repeticaoMinimaArtistaMinutos: repeticaoMaxArtista,
      candidatosMax: TETOS.repeticaoCandidatosMax,
      /* v3.2.1: relaxamento da janela inicial (virada do
       * dia) nomeado a parte p/ Resumo/previa, e efetivo
       * por bloco (sobrescrita) sem recalcular. */
      virada: { relaxamentos: 0, violacoes: 0, exemplos: [] },
      efetivoPorBloco: opcoesRepeticaoPorBlocoInterno(config),
      diasSemeados: 0
    };
    /* Ancora de 7 dias (epoch) + semente da virada
     * (v3.2.1): dentro da semana a linha de hoje e
     * semeada pela de ontem (identica a ouvida); no
     * dia-ancora a semente NAO recomeca do zero: semeia
     * com a linha de ontem calculada na semana anterior
     * (modo base, sem recursao infinita entre semanas).
     * Medido (pool 80/artistas 80/rep 180, 28 dias):
     * violacoes de virada 86 (v3.2.0, so dias-ancora) ->
     * 0. Residual declarado: a linha de ontem em modo
     * base pode diferir da ouvida quando o acervo nao
     * alcanca o intervalo; ai o relaxamento da janela
     * inicial e contado em diagnosticoRepeticao.virada,
     * nunca silencioso. Limite acima de 1 dia semeia ate
     * 7 dias anteriores (cache por chamada: no maximo
     * 14 linhas distintas, so com repeticao ligada;
     * repeticao 0 = linha padrao byte a byte). */
    var epochDia = Math.floor(Date.UTC(ano, mes - 1, dia) / 86400000);
    var ancoraRep = (interno && interno.ancoraRep !== undefined)
      ? interno.ancoraRep
      : epochDia - (((epochDia % 7) + 7) % 7);
    var semVirada = !!(interno && interno.semDiagnosticoVirada);
    var cacheRep = (interno && interno.cacheRep) ||
      Object.create(null);
    var chaveCacheRep = epochDia + "|" + ancoraRep + "|" +
      (semVirada ? "1" : "0");
    if (repeticaoLigada && cacheRep[chaveCacheRep]) {
      return cacheRep[chaveCacheRep];
    }
    if (repeticaoLigada) {
      var diasSemente = Math.min(7, Math.max(1,
        Math.ceil(Math.max(repeticaoMaxMusica,
          repeticaoMaxArtista) / 1440)));
      diagnosticoRepeticao.diasSemeados = diasSemente;
      for (var ks = 1; ks <= diasSemente; ks++) {
        var epochAnterior = epochDia - ks;
        /* Modo base (semana anterior p/ semente): nao
         * cruza a ancora dele, senao a recursao entre
         * semanas nao termina. */
        if (semVirada && epochAnterior < ancoraRep) break;
        var dataAnterior = new Date(epochAnterior * 86400000);
        var linhaAnterior = construirLinhaDoTempo(config, grade,
          dataAnterior.getUTCFullYear(),
          dataAnterior.getUTCMonth() + 1,
          dataAnterior.getUTCDate(), {
            ancoraRep: epochAnterior >= ancoraRep
              ? ancoraRep : ancoraRep - 7,
            semDiagnosticoVirada: semVirada ||
              epochAnterior < ancoraRep,
            semConferenciaVirada:
              !!(interno && interno.semConferenciaVirada),
            cacheRep: cacheRep
          });
        var deslocamento = -ks * SEGUNDOS_DIA;
        var limiteAnterior = SEGUNDOS_DIA -
          Math.max(repeticaoMaxMusica, repeticaoMaxArtista) * 60 +
          (ks - 1) * SEGUNDOS_DIA;
        linhaAnterior.forEach(function (item) {
          if (item.tipo !== "musica" ||
              item.inicio < limiteAnterior) return;
          var inicioRelativo = item.inicio + deslocamento;
          var chaveArq = normalizarCaminho(item.arquivo)
            .toLowerCase();
          if (!(chaveArq in historicoArquivo) ||
              historicoArquivo[chaveArq] < inicioRelativo) {
            historicoArquivo[chaveArq] = inicioRelativo;
          }
          var artistaAnterior = artistaDoArquivo(item.arquivo);
          if (artistaAnterior &&
              (!(artistaAnterior in historicoArtista) ||
               historicoArtista[artistaAnterior] <
                 inicioRelativo)) {
            historicoArtista[artistaAnterior] = inicioRelativo;
          }
        });
      }
    }
    function escolherMusica(filaObj, pool, opcoes) {
      var repMusica = opcoes.repeticaoMinimaMusicaMinutos;
      var repArtista = opcoes.repeticaoMinimaArtistaMinutos;
      if (!(repMusica > 0) && !(repArtista > 0)) {
        return proximoSemColada(filaObj, pool);
      }
      var buffer = filaObj._bufferRepeticao ||
        (filaObj._bufferRepeticao = []);
      var alvo = Math.min(pool.length, TETOS.repeticaoCandidatosMax);
      while (buffer.length < alvo) {
        var proximo = filaObj.proximo();
        if (!proximo) break;
        buffer.push(proximo);
      }
      if (!buffer.length) return null;
      var melhorIndice = 0, melhorFolga = -1;
      for (var i = 0; i < buffer.length; i++) {
        var candidato = buffer[i];
        var chave = normalizarCaminho(candidato.arquivo).toLowerCase();
        var colada = pool.length > 1 && chave === ultimoArquivoTocada;
        var intervaloMusica = (chave in historicoArquivo)
          ? cursor - historicoArquivo[chave] : Infinity;
        var artista = artistaDoArquivo(candidato.arquivo);
        var intervaloArtista = (artista &&
            (artista in historicoArtista))
          ? cursor - historicoArtista[artista] : Infinity;
        var elegivel = !colada &&
          (!(repMusica > 0) || intervaloMusica >= repMusica * 60) &&
          (!(repArtista > 0) || !artista ||
            intervaloArtista >= repArtista * 60);
        if (elegivel) {
          return buffer.splice(i, 1)[0];
        }
        var folga = Math.min(
          repMusica > 0 ? intervaloMusica / (repMusica * 60) : Infinity,
          (repArtista > 0 && artista)
            ? intervaloArtista / (repArtista * 60) : Infinity,
          colada ? 0 : Infinity);
        if (folga > melhorFolga) {
          melhorFolga = folga;
          melhorIndice = i;
        }
      }
      var escolhido = buffer.splice(melhorIndice, 1)[0];
      diagnosticoRepeticao.relaxamentos += 1;
      var naVirada = cursor <
        Math.max(repeticaoMaxMusica, repeticaoMaxArtista) * 60;
      if (naVirada) {
        diagnosticoRepeticao.virada.relaxamentos += 1;
      }
      if (diagnosticoRepeticao.exemplos.length < 10 ||
          (naVirada &&
           diagnosticoRepeticao.virada.exemplos.length < 10)) {
        var chaveEsc = normalizarCaminho(escolhido.arquivo)
          .toLowerCase();
        var artistaEsc = artistaDoArquivo(escolhido.arquivo);
        var exemploRelax = {
          arquivo: escolhido.arquivo, inicio: cursor,
          origem: naVirada ? "virada" : "dia",
          intervaloMusicaMinutos: (chaveEsc in historicoArquivo)
            ? Math.round((cursor - historicoArquivo[chaveEsc]) / 6) / 10
            : null,
          intervaloArtistaMinutos: (artistaEsc &&
              (artistaEsc in historicoArtista))
            ? Math.round((cursor - historicoArtista[artistaEsc]) / 6) / 10
            : null,
          limiteMusicaMinutos: repMusica,
          limiteArtistaMinutos: repArtista
        };
        if (diagnosticoRepeticao.exemplos.length < 10) {
          diagnosticoRepeticao.exemplos.push(exemploRelax);
        }
        if (naVirada &&
            diagnosticoRepeticao.virada.exemplos.length < 10) {
          diagnosticoRepeticao.virada.exemplos.push(exemploRelax);
        }
      }
      return escolhido;
    }

    /* ----- marcas automaticas do dia (v3.2.0) -----
     * Sinal, hora certa e comercial sao marcas
     * independentes, cada uma nos minutos dela, com
     * quantidade/modo/janela proprios. Opcoes da marca =
     * bloco do inicio da hora dela. Prioridade em marca
     * coincidente: sinal/hora (ordem sinalHoraOrdem) >
     * comercial > insercao/vinheta. */
    var eventos = eventosDoDia(config, grade, ano, mes, dia);
    var marcas = [];
    var marcasComerciaisDia = [];
    for (var hm = 0; hm < 24; hm++) {
      var blocoHoraMarca = blocoEm(config, ano, mes, dia, hm * 3600);
      var opcoesHora = resolverOpcoes(config, blocoHoraMarca);
      var prioSinal = opcoesHora.sinalHoraOrdem === "hora-sinal" ? 1 : 0;
      if (opcoesHora.sinal) {
        opcoesHora.sinalMinutos.forEach(function (minuto) {
          marcas.push({ tempo: hm * 3600 + minuto * 60, tipo: "sinal",
            opcoes: opcoesHora, prioridade: prioSinal });
        });
      }
      if (opcoesHora.horaCerta) {
        opcoesHora.horaCertaMinutos.forEach(function (minuto) {
          marcas.push({ tempo: hm * 3600 + minuto * 60, tipo: "hora",
            opcoes: opcoesHora, prioridade: 1 - prioSinal });
        });
      }
      opcoesHora.comerciaisMinutos.forEach(function (minuto) {
        marcasComerciaisDia.push(hm * 3600 + minuto * 60);
      });
      if (opcoesHora.comerciais) {
        opcoesHora.comerciaisMinutos.forEach(function (minuto) {
          marcas.push({ tempo: hm * 3600 + minuto * 60,
            tipo: "comercial", opcoes: opcoesHora, prioridade: 2 });
        });
      }
    }
    /* Marca virtual das 24:00 (so para o corte da ultima
     * musica do dia, como a proximaHora=86400 da v3.1.7:
     * cortada/cortadaNaVirada da ultima musica nao mudam;
     * ela nunca toca nesta linha). */
    var opcoesVirada = resolverOpcoes(config,
      blocoEm(config, ano, mes, dia, SEGUNDOS_DIA - 1));
    var prioSinalVirada =
      opcoesVirada.sinalHoraOrdem === "hora-sinal" ? 1 : 0;
    if (opcoesVirada.sinal &&
        opcoesVirada.sinalMinutos.indexOf(0) >= 0) {
      marcas.push({ tempo: SEGUNDOS_DIA, tipo: "sinal",
        opcoes: opcoesVirada, prioridade: prioSinalVirada });
    }
    if (opcoesVirada.horaCerta &&
        opcoesVirada.horaCertaMinutos.indexOf(0) >= 0) {
      marcas.push({ tempo: SEGUNDOS_DIA, tipo: "hora",
        opcoes: opcoesVirada, prioridade: 1 - prioSinalVirada });
    }
    marcas.sort(function (a, b) {
      return a.tempo - b.tempo || a.prioridade - b.prioridade;
    });

    /* Supressao (v1.4 proximidade; v3.2.0 configuravel
     * por tipo; v3.2.1 semantica fechada): evento com
     * sinal/hora que TOCA suprime no maximo UMA marca
     * automatica de cada tipo, a mais proxima do inicio
     * do evento, se ela estiver a ate
     * supressaoSinalHoraMinutos (padrao 10, teto 1440
     * declarado) dele, e somente marca do MESMO DIA
     * civil da radio do evento: supressao grande nao
     * come o 00:00 do dia seguinte nem apaga o dia -
     * evento 23:55 com supressao 1440 suprime so a
     * marca mais proxima daquele dia/tipo (23:00 no
     * padrao de marcas) e as demais tocam, inclusive o
     * 00:00 seguinte. Evento de ontem/amanha nao
     * suprime marca de hoje. Empate de distancia:
     * suprime a marca anterior. 0 desliga (mesmo
     * colado). N vale pelo bloco do inicio da hora da
     * MARCA (opcoes da marca, regra declarada).
     * Comercial explicito idem classe: no maximo UMA
     * marca comercial do mesmo dia, a elegivel mais
     * proxima (ate 10 min antes do inicio do evento ou
     * colada ate 5 min depois dele), alem do colado de
     * 5 min apos o fim do comercial explicito no mesmo
     * dia. Marca comercial 10 min depois do evento
     * toca (exemplo 07:35/07:45 da linha padrao nao
     * muda). */
    var suprimirSinal = Object.create(null);
    var suprimirHora = Object.create(null);
    var suprimirComercial = Object.create(null);
    function suprimirMarcaProxima(tipo, inicioSeg) {
      var melhor = null, melhorDistancia = Infinity;
      for (var i = 0; i < marcas.length; i++) {
        /* tempo >= SEGUNDOS_DIA e a marca virtual 24:00
         * (00:00 de amanha): nunca suprimida por evento
         * de hoje. */
        if (marcas[i].tipo !== tipo ||
            marcas[i].tempo >= SEGUNDOS_DIA) continue;
        var distancia = Math.abs(marcas[i].tempo - inicioSeg);
        if (distancia < melhorDistancia) {
          melhorDistancia = distancia;
          melhor = marcas[i];
        }
      }
      if (!melhor) return;
      var limite = melhor.opcoes.supressaoSinalHoraMinutos;
      if (limite > 0 && melhorDistancia <= limite * 60) {
        if (tipo === "sinal") suprimirSinal[melhor.tempo] = true;
        else suprimirHora[melhor.tempo] = true;
      }
    }
    function suprimirComercialProximo(inicioSeg) {
      var melhor = null, melhorDistancia = Infinity;
      marcasComerciaisDia.forEach(function (marca) {
        var antes = inicioSeg - marca;
        var depois = marca - inicioSeg;
        if (!((antes >= 0 && antes <= 600) ||
            (depois >= 0 && depois <= 300))) return;
        var distancia = Math.abs(marca - inicioSeg);
        if (distancia < melhorDistancia) {
          melhorDistancia = distancia;
          melhor = marca;
        }
      });
      if (melhor !== null) suprimirComercial[melhor] = true;
    }
    eventos.forEach(function (ev) {
      /* Independencia (v3.2.2): cada tipo suprime so a
       * marca do seu tipo, no maximo uma por evento. */
      var tiposSupressao = Object.create(null);
      ev.passos.forEach(function (passo) {
        var tipoSup = tipoSupressaoPasso(
          passo, grade, arquivos, ev);
        if (tipoSup) tiposSupressao[tipoSup] = true;
      });
      if (tiposSupressao.sinal) {
        suprimirMarcaProxima("sinal", ev.inicioSeg);
      }
      if (tiposSupressao.hora) {
        suprimirMarcaProxima("hora", ev.inicioSeg);
      }
      if (ev.passos.some(passoEhComercial)) {
        suprimirComercialProximo(ev.inicioSeg);
      }
    });

    var linha = [];
    var linhaCortada = false;
    var cursor = 0;
    var musicasDesdeVinheta = 0;
    var marcaIdx = 0;
    var grupoSinalHoraTempo = null;
    var grupoSinalHoraInicio = 0;

    /* Estado do evento em execucao (sequencia explicita ou preenchimento). */
    var evIdx = 0;
    var eventoAtual = null; /* {evento, fim, passoIdx, restante,
                               preenchimentoPasta|null=sequencia,
                               explicitoInicio} */
    var ultimoExplicito = null;        /* {inicio, fim} da ultima sequencia */
    var ultimoComercialExplicitoFim = -Infinity;

    function proximoEvento() {
      return evIdx < eventos.length ? eventos[evIdx] : null;
    }

    /* Limite (s do dia) ate onde um item automatico/preenchimento pode ir
     * sem atropelar o proximo evento. Infinity = sem corte de evento. */
    function limitePara(duracaoItem) {
      if (eventoAtual && eventoAtual.preenchimentoPasta === null &&
          !eventoAtual.preenchendo) {
        return eventoAtual.fim; /* sequencia explicita: proximo evento corta */
      }
      var prox = eventoAtual ? (eventos[evIdx + 1] || null) : proximoEvento();
      if (!prox) return eventoAtual ? eventoAtual.fim : Infinity;
      if (cursor >= prox.inicioSeg) return Infinity; /* evento devido: loop comeca ele */
      if (cursor + duracaoItem <= prox.inicioSeg) return Infinity;
      if (prox.inicioModo === "cortar") return prox.inicioSeg;
      return (cursor + duracaoItem <= prox.inicioSeg + prox.janelaSegundos)
        ? Infinity : prox.inicioSeg;
    }

    function empurrar(tipo, item, bloco, extras, limite) {
      if (cursor >= SEGUNDOS_DIA || !item) return 0;
      if (linha.length >= LINHA_MAX_ITENS) {
        linhaCortada = true;
        return 0;
      }
      var duracao = Math.min(item.duracao, SEGUNDOS_DIA - cursor);
      if (limite !== undefined && limite !== Infinity) {
        duracao = Math.min(duracao, limite - cursor);
      }
      if (duracao <= 0) return 0;
      /* Textos limitados (v3.1.3): titulo/nome/pasta plantado
       * gigante nao repete sem teto em cada item da linha
       * (arquivo continua exato: e o caminho que toca). */
      var registro = {
        tipo: tipo,
        arquivo: item.arquivo,
        titulo: cortarTexto(String(item.titulo || item.arquivo), 500),
        pasta: cortarTexto(
          String(item.pasta || (bloco && bloco.pasta) || ""), 500),
        bloco: bloco ? cortarTexto(String(bloco.nome || ""), 200) : "",
        inicio: cursor,
        fim: cursor + duracao,
        duracao: duracao,
        duracaoArquivo: item.duracao,
        cortada: duracao < item.duracao
      };
      if (extras) {
        Object.keys(extras).forEach(function (k) {
          Object.defineProperty(registro, k, {
            value: extras[k], enumerable: true,
            writable: true, configurable: true
          });
        });
      }
      linha.push(registro);
      if (tipo === "musica") {
        historicoArquivo[normalizarCaminho(item.arquivo)
          .toLowerCase()] = cursor;
        var artistaTocada = artistaDoArquivo(item.arquivo);
        if (artistaTocada) historicoArtista[artistaTocada] = cursor;
      }
      cursor += duracao;
      ultimoArquivoTocada =
        normalizarCaminho(item.arquivo).toLowerCase();
      return duracao;
    }

    function blocoExibicao(blocoAuto) {
      if (!eventoAtual) return blocoAuto;
      var copia = Object.create(null); /* sem prototipo: campo ausente nao rele poluicao */
      Object.keys(blocoAuto).forEach(function (k) {
        Object.defineProperty(copia, k, {
          value: blocoAuto[k], enumerable: true,
          writable: true, configurable: true
        });
      });
      copia.nome = eventoAtual.evento.nome;
      return copia;
    }

    function encerrarEvento() {
      if (!eventoAtual) return;
      if (eventoAtual.explicitoInicio !== null &&
          eventoAtual.explicitoFim === null) {
        eventoAtual.explicitoFim = cursor;
        ultimoExplicito = { inicio: eventoAtual.explicitoInicio, fim: cursor };
      }
      eventoAtual = null;
      evIdx += 1;
    }

    function comecarEvento() {
      var ev = eventos[evIdx];
      var fim = (evIdx + 1 < eventos.length)
        ? eventos[evIdx + 1].inicioSeg : SEGUNDOS_DIA;
      eventoAtual = {
        evento: ev, fim: fim, passoIdx: 0, restante: null,
        preenchendo: false, preenchimentoPasta: null,
        explicitoInicio: cursor, explicitoFim: null
      };
    }

    /* Um item da sequencia explicita; devolve true se consumiu a iteracao. */
    function executarPasso() {
      var ev = eventoAtual.evento;
      if (eventoAtual.passoIdx >= ev.passos.length) {
        /* Sequencia acabou: preenche ate o proximo evento, sem buraco. */
        eventoAtual.explicitoFim = cursor;
        ultimoExplicito = { inicio: eventoAtual.explicitoInicio, fim: cursor };
        eventoAtual.preenchendo = true;
        eventoAtual.preenchimentoPasta = pastaPreenchimentoDe(ev);
        return false; /* cai nas regras automaticas de preenchimento */
      }
      var passo = ev.passos[eventoAtual.passoIdx];

      if (passo.ateProximoEvento) {
        /* Pasta base ate o proximo evento, regras automaticas por cima.
         * Passos seguintes nao tocam (ferramenta recusa salvar assim).
         * Base vinheta/comercial vale DESDE A ENTRADA (v1.6, cruzado
         * na v1.7): base NAO-VAZIA de vinheta OU comercial faz as
         * DUAS coisas ja na entrada - zera o contador de vinheta E
         * suprime a marca comercial ja devida. So zerar deixava a
         * marca disparar antes da base de vinheta; so suprimir
         * deixava a vinheta automatica devida disparar antes da base
         * de comercial. Base vazia/inexistente nao zera nem suprime:
         * ela nao toca, entao o automatico continua valendo
         * (preenche o bloco). */
        eventoAtual.explicitoFim = cursor;
        ultimoExplicito = { inicio: eventoAtual.explicitoInicio, fim: cursor };
        eventoAtual.preenchendo = true;
        eventoAtual.preenchimentoPasta =
          passo.tipo === "vinheta" ? "vinhetas"
          : passo.tipo === "comercial" ? "comerciais" : passo.pasta;
        eventoAtual.preenchimentoVinhetaAutomatica =
          passo.tipo === "vinheta";
        /* Base da mesma pasta de uma insercao: zera o contador dela
         * (e a insercao fica suprimida enquanto a base toca) - SO
         * se a base tem arquivo: base vazia nao toca, entao nao
         * zera contador de ninguem (v3.0.4). */
        var vinhetaBase = vinhetaResolvida(resolverOpcoes(config,
          blocoEm(config, ano, mes, dia, cursor)));
        var baseResolvida = eventoAtual.preenchimentoVinhetaAutomatica
          ? { canonica: vinhetaBase.canonica, pool: vinhetaBase.pool }
          : resolverPasta(grade, eventoAtual.preenchimentoPasta);
        if (baseResolvida.pool.length) {
          zerarInsercaoCanonica(baseResolvida.canonica);
        }
        eventoAtual.passoIdx = ev.passos.length;
        var tipoBase = tipoDaPasta(eventoAtual.preenchimentoPasta);
        if ((tipoBase === "vinheta" || tipoBase === "comercial") &&
            (eventoAtual.preenchimentoVinhetaAutomatica
              ? vinhetaBase.pool.length
              : resolverPasta(grade, eventoAtual.preenchimentoPasta)
                  .pool.length)) {
          musicasDesdeVinheta = 0;
          if (cursor > ultimoComercialExplicitoFim) {
            ultimoComercialExplicitoFim = cursor;
          }
        }
        return false;
      }

      if (eventoAtual.restante === null) {
        eventoAtual.restante = passo.quantidade;
      }

      var item = null;
      var tipo = null;
      if (passo.tipo === "sinal") {
        item = sinalHoraCerta(grade);
        tipo = "sinal-hora";
      } else if (passo.tipo === "hora-certa") {
        item = arquivoHoraCerta(grade, Math.floor(ev.inicioSeg / 3600) % 24,
          Math.floor((ev.inicioSeg % 3600) / 60));
        tipo = "hora-certa";
      } else if (passo.tipo === "arquivo") {
        item = buscarArquivo(grade, arquivos, passo.arquivo);
        tipo = tipoDoArquivo(passo.arquivo);
      } else if (passo.tipo === "vinheta") {
        /* Passo vinheta = rotacao automatica (padrao ou
         * vinhetaPasta escolhida do bloco vigente). */
        tipo = "vinheta";
        var vinhetaPasso = vinhetaResolvida(resolverOpcoes(config,
          blocoEm(config, ano, mes, dia, cursor)));
        if (vinhetaPasso.pool.length) {
          item = proximoSemColada(vinhetaPasso.fila, vinhetaPasso.pool);
        }
      } else {
        var pastaNorm = passo.tipo === "comercial" ? "comerciais" : passo.pasta;
        var resolvido = resolverPasta(grade, pastaNorm);
        var pool = resolvido.pool;
        tipo = tipoDaPasta(resolvido.canonica || pastaNorm);
        if (pool.length) {
          item = proximoSemColada(
            filaDaPasta(resolvido.canonica, pool), pool);
        }
      }

      if (!item) {
        /* Pasta/arquivo faltando ou vazio: pula o passo, nunca trava. */
        eventoAtual.passoIdx += 1;
        eventoAtual.restante = null;
        return true;
      }

      var blocoAuto = blocoEm(config, ano, mes, dia, cursor);
      var bloco = blocoExibicao(blocoAuto);
      var copia = {
        arquivo: item.arquivo, titulo: item.titulo,
        duracao: item.duracao,
        pasta: item.pasta || (passo.tipo === "pasta" ? passo.pasta : "")
      };
      /* Proximo evento "aguardar" vale tambem para o item explicito
       * em curso: se ele termina ate a janela depois do horario do
       * proximo, termina inteiro e o proximo comeca atrasado; se
       * acabaria alem, corta no horario do proximo (prioridade). */
      var limitePasso = eventoAtual.fim;
      var proximoEv = eventos[evIdx + 1] || null;
      if (proximoEv && proximoEv.inicioModo === "aguardar" &&
          cursor + item.duracao <=
            eventoAtual.fim + proximoEv.janelaSegundos) {
        limitePasso = eventoAtual.fim + proximoEv.janelaSegundos;
      }
      empurrar(tipo, copia, bloco,
        { evento: ev.nome, passo: passo.tipo, marca: ev.inicioSeg },
        limitePasso);
      /* Musica EXPLICITA nao conta para a cadencia automatica
       * (v3.0.4): a sequencia do evento manda e congela os
       * contadores - sem divida acumulada nem rajada de
       * vinheta/insercao ao sair, e sem descartar atraso em
       * silencio. Preenchimento/base continua contando (regras
       * automaticas por cima). Taxa do dia no bloco explicito
       * cai: declarado no manual e avisado no Resumo. */
      if (tipo === "vinheta") {
        musicasDesdeVinheta = 0;
        musicasDesdeInsercao = 0;
      }
      if (tipo === "comercial") musicasDesdeInsercao = 0;
      if (tipo === "comercial") ultimoComercialExplicitoFim = cursor;
      /* Passo explicito da pasta de uma insercao zera o contador
       * dela (nao duplica colado logo depois). */
      if (passo.tipo === "pasta" || passo.tipo === "vinheta" ||
          passo.tipo === "comercial") {
        var pastaPasso = passo.tipo === "vinheta"
          ? vinhetaResolvida(resolverOpcoes(config,
              blocoEm(config, ano, mes, dia, cursor))).canonica
          : passo.tipo === "comercial" ? "comerciais" : passo.pasta;
        zerarInsercaoCanonica(resolverPasta(grade, pastaPasso).canonica);
        /* Passo vinheta e passo pasta vinhetas (total) tambem zeram
         * insercao da pasta vinhetas inteira e a da padrao (v3.0.1). */
        if (passo.tipo === "vinheta" ||
            normalizarPasta(passo.pasta || "").toLowerCase() ===
              "vinhetas") {
          zerarInsercaoCanonica("vinhetas");
          zerarInsercaoCanonica("vinhetas/padrao");
        }
        if (passo.tipo === "pasta") {
          zerarInsercaoCanonica(
            normalizarPasta(passo.pasta).toLowerCase());
        }
      } else if (passo.tipo === "arquivo") {
        zerarInsercaoArquivo(passo.arquivo);
      }

      eventoAtual.restante -= 1;
      if (eventoAtual.restante <= 0) {
        eventoAtual.passoIdx += 1;
        eventoAtual.restante = null;
      }
      return true;
    }

    /* Meia-noite e marca como outra qualquer (tempo 0):
     * o loop processa sinal/hora/comercial das 00:00
     * antes da primeira musica; evento as 00:00 tem
     * prioridade e a marca entra depois da sequencia
     * dele (ou e suprimida pela proximidade). */

    var guarda = 0;
    while (cursor < SEGUNDOS_DIA && guarda < 500000 &&
        linha.length < LINHA_MAX_ITENS) {
      guarda += 1;

      /* Evento devido comeca (prioridade sobre o automatico). */
      if (!eventoAtual && proximoEvento() &&
          cursor >= proximoEvento().inicioSeg) {
        comecarEvento();
      }
      if (eventoAtual && cursor >= eventoAtual.fim) {
        /* Fim do segmento (proximo evento ou fim do dia). Item de
         * preenchimento no modo "aguardar" pode ter sido empurrado alem
         * do fim de uma vez (termina dentro da janela); o evento
         * seguinte comeca atrasado logo abaixo, sem item novo aqui. */
        encerrarEvento();
        continue;
      }

      /* Sequencia explicita do evento, passo a passo, na ordem dele. */
      if (eventoAtual && !eventoAtual.preenchendo) {
        if (executarPasso()) continue;
        if (eventoAtual && cursor >= eventoAtual.fim) continue;
        /* virou preenchimento: segue para as regras automaticas */
      }

      var bloco = blocoEm(config, ano, mes, dia, cursor);
      var blocoTela = blocoExibicao(bloco);
      var opcoesBloco = resolverOpcoes(config, bloco);

      /* 1) Marcas devidas (sinal/hora > comercial >
       * insercao/vinheta). Modo "cortar": a musica foi
       * cortada na marca (secao 5). Modo "aguardar" sinal/
       * hora: musica que termina ate a janela depois da
       * marca termina e a marca entra atrasada; alem da
       * janela a musica e cortada na marca. Comercial
       * "aguardar": nunca corta; atraso alem de
       * janelaComercialSegundos pula a marca. Atraso alem
       * da janela do tipo (sequencia explicita, espera de
       * evento, item longo) pula a marca sem empilhar.
       * Sinal/hora coincidentes formam grupo: atraso e
       * janela medidos do inicio do grupo, quantidade
       * repete o item, ordem = sinalHoraOrdem. Fala e a
       * do minuto exato da marca (:30 fala HH30, com o
       * mapeamento 12h existente). */
      if (marcaIdx < marcas.length && cursor >= marcas[marcaIdx].tempo) {
        var marcaAtual = marcas[marcaIdx];
        marcaIdx += 1;
        var opcoesMarca = marcaAtual.opcoes;
        if (marcaAtual.tipo === "comercial") {
          var coladoExplicito =
            cursor - ultimoComercialExplicitoFim <= 300 &&
            ultimoComercialExplicitoFim > marcaAtual.tempo - 300;
          if (!suprimirComercial[marcaAtual.tempo] &&
              cursor - marcaAtual.tempo <=
                opcoesMarca.janelaComercialSegundos &&
              !coladoExplicito && filaComerciais.tamanho) {
            for (var c = 0;
                 c < opcoesMarca.comerciaisPorIntervalo &&
                   cursor < SEGUNDOS_DIA; c++) {
              if (!eventoAtual && proximoEvento() &&
                  cursor >= proximoEvento().inicioSeg) break;
              var itemCom = filaComerciais.proximo();
              if (!itemCom) break;
              empurrar("comercial", itemCom, blocoTela,
                { marca: marcaAtual.tempo,
                  atraso: cursor - marcaAtual.tempo },
                limitePara(itemCom.duracao));
              zerarInsercaoExata("comerciais");
              musicasDesdeInsercao = 0;
              if (eventoAtual && cursor >= eventoAtual.fim &&
                  eventos[evIdx + 1] &&
                  eventos[evIdx + 1].inicioModo === "cortar") break;
            }
          }
          continue;
        }
        if (grupoSinalHoraTempo !== marcaAtual.tempo) {
          grupoSinalHoraTempo = marcaAtual.tempo;
          grupoSinalHoraInicio = cursor;
        }
        var atrasoGrupo = grupoSinalHoraInicio - marcaAtual.tempo;
        var ehSinal = marcaAtual.tipo === "sinal";
        var suprimida = ehSinal
          ? suprimirSinal[marcaAtual.tempo]
          : suprimirHora[marcaAtual.tempo];
        var janelaMarca = ehSinal
          ? opcoesMarca.sinalJanelaSegundos
          : opcoesMarca.horaCertaJanelaSegundos;
        var quantidadeMarca = ehSinal
          ? opcoesMarca.sinalQuantidade
          : opcoesMarca.horaCertaQuantidade;
        if (!suprimida && atrasoGrupo <= janelaMarca &&
            quantidadeMarca > 0) {
          var itemMarca = ehSinal ? sinalHoraCerta(grade)
            : arquivoHoraCerta(grade,
                Math.floor(marcaAtual.tempo / 3600) % 24,
                Math.floor((marcaAtual.tempo % 3600) / 60));
          for (var q = 0; itemMarca && q < quantidadeMarca &&
                 cursor < SEGUNDOS_DIA; q++) {
            if (!eventoAtual && proximoEvento() &&
                cursor >= proximoEvento().inicioSeg) break;
            empurrar(ehSinal ? "sinal-hora" : "hora-certa",
              itemMarca, blocoTela,
              { marca: marcaAtual.tempo, atraso: atrasoGrupo },
              limitePara(itemMarca.duracao));
            if (eventoAtual && cursor >= eventoAtual.fim &&
                eventos[evIdx + 1] &&
                eventos[evIdx + 1].inicioModo === "cortar") break;
          }
        }
        continue;
      }

      /* 3) Insercoes automaticas por pasta (config). Prioridade:
       * hora > comercial > insercao/vinheta. Uma por vez, com pelo
       * menos 1 musica entre duas insercoes (sem colada dupla).
       * Base ateProximoEvento da mesma familia suprime a insercao.
       * ALTERNANCIA JUSTA (v3.0.2) + CREDITO DE ATRASO (v3.0.4):
       * quem toca desconta so a propria cadencia do contador, o
       * atraso acumulado nao e descartado - a taxa de cada regra
       * fica perto da nominal independente da ordem da lista
       * (saturacao so quando a soma das taxas passa de 1 insercao
       * por musica, o teto do espacamento; app/Resumo avisam).
       * Entre insercoes devidas vence a
       * mais atrasada em relacao a propria cadencia
       * (contador/aCadaMusicas; empate = ordem do config). Assim
       * aCadaMusicas=1 nao mata outra regra: o contador da outra
       * continua crescendo ate passar na frente. A vinheta entra
       * na mesma disputa pelo atraso relativo (abaixo): insercao
       * vence no empate, vinheta vence quando esta mais atrasada. */
      var insercaoDevida = null;
      var atrasoInsercao = -1;
      var espacamento = opcoesBloco.espacamentoInsercaoVinhetaMusicas;
      if (musicasDesdeInsercao >= espacamento) {
        for (var ii = 0; ii < insercoes.length; ii++) {
          var ins = insercoes[ii];
          if (ins.contador < ins.aCadaMusicas) continue;
          if (eventoAtual && eventoAtual.preenchendo &&
              eventoAtual.preenchimentoPasta) {
            var baseIns = resolverPasta(grade,
              eventoAtual.preenchimentoPasta);
            /* Base vazia nao suprime: ela nao toca (v3.0.1).
             * Base pai/filho suprime igual (familia, v3.0.2). */
            if (mesmaFamilia(baseIns.canonica, ins.canonica) &&
                baseIns.pool.length) continue;
          }
          var atraso = ins.contador / ins.aCadaMusicas;
          if (atraso > atrasoInsercao) {
            atrasoInsercao = atraso;
            insercaoDevida = ins;
          }
        }
      }
      var vinhetaACada = opcoesBloco.vinhetaACada;
      var vinhetaAtual = vinhetaResolvida(opcoesBloco);
      /* Espacamento (v3.2.0, padrao 1 = v3.0.4): pelo
       * menos N musicas entre insercao/vinheta automatica
       * em qualquer combinacao e sentido; 0 permite
       * colada. O credito de atraso preserva a cadencia. */
      var vinhetaDevida = vinhetaACada > 0 &&
        musicasDesdeVinheta >= vinhetaACada &&
        vinhetaAtual.pool.length &&
        musicasDesdeInsercao >= espacamento;
      var atrasoVinheta = vinhetaDevida
        ? musicasDesdeVinheta / vinhetaACada : -1;
      if (insercaoDevida && atrasoVinheta > atrasoInsercao) {
        insercaoDevida = null; /* vinheta mais atrasada: vez dela */
      }
      if (insercaoDevida) {
        /* CREDITO DE ATRASO preservado (v3.0.4): desconta so a
         * cadencia, nao zera. Zerar descartava o atraso acumulado
         * na disputa e distorcia a taxa da regra perdedora
         * (2+3: a de 3 virava 1 a cada 4; 3+2: a de 2 virava 1 a
         * cada 3). Teto de aCada-1 evita rajada de backlog. */
        insercaoDevida.contador = Math.min(
          insercaoDevida.contador - insercaoDevida.aCadaMusicas,
          insercaoDevida.aCadaMusicas - 1);
        musicasDesdeInsercao = 0;
        var itemIns = proximoSemColada(
          filaDaPasta(insercaoDevida.canonica, insercaoDevida.pool),
          insercaoDevida.pool);
        if (itemIns) {
          empurrar("insercao", itemIns, blocoTela,
            { pastaInsercao: insercaoDevida.pasta },
            limitePara(itemIns.duracao));
          continue;
        }
      }

      /* 4) Vinheta a cada N musicas (N do bloco ou geral; 0 desliga).
       * Disputa justa com insercao pelo atraso relativo (v3.0.2). */
      if (vinhetaDevida) {
        /* Mesmo credito de atraso da insercao (v3.0.4). */
        musicasDesdeVinheta = Math.min(
          musicasDesdeVinheta - vinhetaACada, vinhetaACada - 1);
        var itemVin = vinhetaAtual.fila.proximo();
        empurrar("vinheta", itemVin, blocoTela, {},
          limitePara(itemVin.duracao));
        /* Vinheta automatica zera insercao da mesma pasta
         * e o espacamento (padrao: vinhetas/padrao e
         * vinhetas total, como na v3.1.7). */
        zerarInsercaoExata(vinhetaAtual.canonica);
        if (vinhetaAtual.padrao) zerarInsercaoExata("vinhetas");
        musicasDesdeInsercao = 0;
        continue;
      }

      /* 5) Musica: pasta do preenchimento do evento, ou pasta do bloco.
       * Preenchimento com pasta vazia/inexistente NAO cai para todas
       * as musicas: volta para a pasta do bloco vigente (sem buraco;
       * bloco vazio e que usa as outras, regra declarada do bloco). */
      var poolMusica, filaMusica, pastaMusica;
      var usandoPreenchimento = false;
      if (eventoAtual && eventoAtual.preenchendo &&
          eventoAtual.preenchimentoVinhetaAutomatica) {
        poolMusica = vinhetaAtual.pool;
        if (poolMusica.length) {
          usandoPreenchimento = true;
          pastaMusica = vinhetaAtual.canonica;
          filaMusica = vinhetaAtual.fila;
        }
      } else if (eventoAtual && eventoAtual.preenchendo &&
          eventoAtual.preenchimentoPasta) {
        var resolvidoPreench = resolverPasta(
          grade, eventoAtual.preenchimentoPasta);
        poolMusica = resolvidoPreench.pool;
        if (poolMusica.length) {
          usandoPreenchimento = true;
          pastaMusica = eventoAtual.preenchimentoPasta;
          filaMusica = filaDaPasta(resolvidoPreench.canonica, poolMusica);
        }
      }
      if (!usandoPreenchimento) {
        pastaMusica = bloco.pasta;
        var resolvidoBloco = resolverBlocoComOpcoes(grade, bloco,
          opcoesBloco);
        poolMusica = resolvidoBloco.pool;
        filaMusica = resolvidoBloco.novasAplicadas
          ? fila("musicas|" +
              resolvidoBloco.canonica.slice("musicas/".length) +
              "+novas", poolMusica)
          : filaDaPasta(resolvidoBloco.canonica, poolMusica);
      }
      if (!poolMusica.length) break;
      var tipoMusicaPrevio = usandoPreenchimento
        ? tipoDaPasta(eventoAtual.preenchimentoPasta) : "musica";
      var item = tipoMusicaPrevio === "musica"
        ? escolherMusica(filaMusica, poolMusica, opcoesBloco)
        : proximoSemColada(filaMusica, poolMusica);
      if (!item) break;
      var fimNatural = cursor + item.duracao;
      var duracaoEfetiva = item.duracao;
      var cortadaNaVirada = false;
      var cortadaNaMarca = false;
      /* Corte na proxima marca que exige (v3.2.0): sinal/
       * hora "cortar" sempre; sinal/hora "aguardar" se a
       * musica acabaria alem da janela; comercial so no
       * "cortar". Marca suprimida, sem arquivo ou com
       * quantidade 0 nao corta. Varre marcas dentro da
       * musica: marca aguardar que a musica atravessa
       * dentro da janela nao impede corte numa marca
       * posterior dentro da mesma musica. */
      for (var mi = marcaIdx; mi < marcas.length &&
             marcas[mi].tempo < fimNatural; mi++) {
        var tempoMarca = marcas[mi].tempo;
        if (tempoMarca <= cursor) continue;
        var exigeCorte = false, tiposCorte = [];
        for (var mj = mi; mj < marcas.length &&
               marcas[mj].tempo === tempoMarca; mj++) {
          var m = marcas[mj];
          if (m.tipo === "comercial") {
            if (!suprimirComercial[tempoMarca] &&
                filaComerciais.tamanho &&
                m.opcoes.comerciaisModo === "cortar") {
              exigeCorte = true;
              tiposCorte.push("comercial");
            }
          } else if (m.tipo === "sinal") {
            if (!suprimirSinal[tempoMarca] &&
                m.opcoes.sinalQuantidade > 0 &&
                sinalHoraCerta(grade) &&
                (m.opcoes.sinalModo === "cortar" ||
                  fimNatural - tempoMarca >
                    m.opcoes.sinalJanelaSegundos)) {
              exigeCorte = true;
              tiposCorte.push("sinal");
            }
          } else {
            if (!suprimirHora[tempoMarca] &&
                m.opcoes.horaCertaQuantidade > 0 &&
                arquivoHoraCerta(grade,
                  Math.floor(tempoMarca / 3600) % 24,
                  Math.floor((tempoMarca % 3600) / 60)) &&
                (m.opcoes.horaCertaModo === "cortar" ||
                  fimNatural - tempoMarca >
                    m.opcoes.horaCertaJanelaSegundos)) {
              exigeCorte = true;
              tiposCorte.push("hora");
            }
          }
        }
        mi = mj - 1;
        if (exigeCorte) {
          duracaoEfetiva = tempoMarca - cursor;
          cortadaNaVirada = tiposCorte.indexOf("sinal") >= 0 ||
            tiposCorte.indexOf("hora") >= 0;
          cortadaNaMarca = tiposCorte.indexOf("comercial") >= 0 &&
            !cortadaNaVirada;
          break;
        }
      }
      var limiteEvento = limitePara(item.duracao);
      var cortadaNoEvento = false;
      if (limiteEvento !== Infinity && cursor + duracaoEfetiva > limiteEvento) {
        duracaoEfetiva = limiteEvento - cursor;
        cortadaNoEvento = true;
      }
      if (duracaoEfetiva <= 0) {
        /* Encostado no horario do evento: comeca o evento sem empurrar
         * item de duracao zero (e sem loop). */
        if (!eventoAtual && proximoEvento()) { comecarEvento(); continue; }
        if (eventoAtual) { encerrarEvento(); continue; }
        break;
      }
      var copiaMusica = {
        arquivo: item.arquivo, titulo: item.titulo,
        duracao: duracaoEfetiva,
        pasta: item.pasta || pastaMusica
      };
      var tipoMusica = usandoPreenchimento
        ? tipoDaPasta(eventoAtual.preenchimentoPasta) : "musica";
      var extrasMusica = { cortadaNaVirada: cortadaNaVirada };
      if (cortadaNaMarca) extrasMusica.cortadaNaMarca = true;
      if (cortadaNoEvento) extrasMusica.cortadaNoEvento = true;
      if (eventoAtual) extrasMusica.evento = eventoAtual.evento.nome;
      empurrar(tipoMusica, copiaMusica, blocoTela, extrasMusica);
      /* duracaoArquivo real, mesmo quando cortada: */
      if (linha.length) linha[linha.length - 1].duracaoArquivo = item.duracao;
      if (tipoMusica === "musica") {
        musicasDesdeVinheta += 1;
        /* Preenchimento VAZIO nao conta como base da familia:
         * as musicas do bloco contam para a insercao normal. */
        var excetoPreench = null;
        if (usandoPreenchimento && eventoAtual &&
            eventoAtual.preenchimentoPasta) {
          var resPreench = eventoAtual.preenchimentoVinhetaAutomatica
            ? { canonica: vinhetaAtual.canonica,
                pool: vinhetaAtual.pool }
            : resolverPasta(grade, eventoAtual.preenchimentoPasta);
          if (resPreench.pool.length) excetoPreench = resPreench.canonica;
        }
        contarMusicaInsercoes(excetoPreench);
      }
      if (tipoMusica === "vinheta") musicasDesdeVinheta = 0;
      if (tipoMusica === "comercial") ultimoComercialExplicitoFim = cursor;
    }
    if (linha.length >= LINHA_MAX_ITENS && cursor < SEGUNDOS_DIA) {
      linhaCortada = true;
    }
    if (repeticaoLigada && epochDia === ancoraRep && !semVirada &&
        !(interno && interno.semConferenciaVirada)) {
      /* Conferencia da virada contra a linha de ontem
       * OUVIDA (standalone): a semente do dia-ancora vem
       * da semana anterior em modo base e pode diferir
       * dela; repeticao abaixo do limite na janela
       * inicial e contada em virada.violacoes com
       * exemplos, nunca silenciosa (relaxamentos conta
       * o relaxamento do automatico contra a semente). */
      var ontemOuvida = new Date((epochDia - 1) * 86400000);
      var linhaOuvida = construirLinhaDoTempo(config, grade,
        ontemOuvida.getUTCFullYear(),
        ontemOuvida.getUTCMonth() + 1,
        ontemOuvida.getUTCDate(), {
          ancoraRep: ancoraRep - 7,
          semDiagnosticoVirada: false,
          /* Sem isto a conferencia regrediria semana a
           * semana sem fim. */
          semConferenciaVirada: true, cacheRep: cacheRep
        });
      var ultimoOuvidaArquivo = Object.create(null);
      var ultimoOuvidaArtista = Object.create(null);
      linhaOuvida.forEach(function (item) {
        if (item.tipo !== "musica") return;
        ultimoOuvidaArquivo[normalizarCaminho(item.arquivo)
          .toLowerCase()] = item.inicio - SEGUNDOS_DIA;
        var artistaOuvida = artistaDoArquivo(item.arquivo);
        if (artistaOuvida) {
          ultimoOuvidaArtista[artistaOuvida] =
            item.inicio - SEGUNDOS_DIA;
        }
      });
      var janelaVirada = Math.max(repeticaoMaxMusica,
        repeticaoMaxArtista) * 60;
      linha.forEach(function (item) {
        if (item.tipo !== "musica" ||
            item.inicio >= janelaVirada) return;
        var chaveItem = normalizarCaminho(item.arquivo)
          .toLowerCase();
        var artistaItem = artistaDoArquivo(item.arquivo);
        var intervaloMusica = (chaveItem in ultimoOuvidaArquivo)
          ? item.inicio - ultimoOuvidaArquivo[chaveItem]
          : Infinity;
        var intervaloArtista = (artistaItem &&
            (artistaItem in ultimoOuvidaArtista))
          ? item.inicio - ultimoOuvidaArtista[artistaItem]
          : Infinity;
        if ((repeticaoMaxMusica > 0 &&
              intervaloMusica < repeticaoMaxMusica * 60) ||
            (repeticaoMaxArtista > 0 && artistaItem &&
              intervaloArtista < repeticaoMaxArtista * 60)) {
          diagnosticoRepeticao.virada.violacoes += 1;
          if (diagnosticoRepeticao.virada.exemplos.length < 10 &&
              !diagnosticoRepeticao.virada.exemplos.some(
                function (e) {
                  return e.arquivo === item.arquivo &&
                    e.inicio === item.inicio;
                })) {
            diagnosticoRepeticao.virada.exemplos.push({
              arquivo: item.arquivo, inicio: item.inicio,
              origem: "virada",
              intervaloMusicaMinutos:
                intervaloMusica === Infinity ? null
                  : Math.round(intervaloMusica / 6) / 10,
              intervaloArtistaMinutos:
                intervaloArtista === Infinity ? null
                  : Math.round(intervaloArtista / 6) / 10,
              limiteMusicaMinutos: repeticaoMaxMusica,
              limiteArtistaMinutos: repeticaoMaxArtista
            });
          }
        }
      });
    }
    if (repeticaoLigada) {
      Object.defineProperty(linha, "diagnosticoRepeticao", {
        value: diagnosticoRepeticao, enumerable: false
      });
    }
    Object.defineProperty(linha, "diagnosticoConfig", {
      value: validarConfigInterno(config), enumerable: false
    });
    var corteEventos = eventos.corteAgregado || null;
    if (linhaCortada || corteEventos) {
      /* Nao enumeravel: JSON/SHA da linha normal nao mudam;
       * o app le e avisa agregado nomeando o omitido. */
      Object.defineProperty(linha, "corteAgregado", {
        value: {
          linhaCortada: linhaCortada,
          itens: linha.length,
          tetoItens: LINHA_MAX_ITENS,
          eventosOmitidos: corteEventos
            ? corteEventos.eventosOmitidos : 0,
          passosOmitidos: corteEventos
            ? corteEventos.passosOmitidos : 0
        },
        enumerable: false
      });
    }
    if (repeticaoLigada) cacheRep[chaveCacheRep] = linha;
    return linha;
  }

  function buscarItem(linha, segundosDoDia) {
    if (!linha || !linha.length) {
      return { item: null, indice: -1, posicao: 0, restante: 0, proximo: null, motivo: "grade-vazia" };
    }
    var seg = Math.max(0, Math.min(segundosDoDia, SEGUNDOS_DIA - 0.001));
    var lo = 0, hi = linha.length - 1, achado = linha.length - 1;
    while (lo <= hi) {
      var meio = (lo + hi) >> 1;
      if (seg < linha[meio].inicio) { hi = meio - 1; }
      else if (seg >= linha[meio].fim) { lo = meio + 1; }
      else { achado = meio; break; }
      achado = Math.max(0, Math.min(lo, linha.length - 1));
    }
    var item = linha[achado];
    return {
      item: item,
      indice: achado,
      posicao: Math.max(0, seg - item.inicio),
      restante: Math.max(0, item.fim - seg),
      proximo: linha[achado + 1] || null,
      motivo: ""
    };
  }

  /* Agora no fuso fixo da radio (v3.1.5): mesmo instante
   * absoluto = mesma data/segundos da radio para todo ouvinte,
   * esteja ele em Fortaleza, Lisboa ou Toquio. Intl com
   * timeZone faz a conversao (inclusive horario de verao
   * historico do fuso escolhido). Fuso ausente = padrao;
   * fuso invalido = padrao com fusoInvalido nomeando o valor
   * (fail-closed: nunca cai para o fuso do ouvinte). */
  function fusoRadioValido(fuso) {
    if (typeof fuso !== "string" || !fuso || fuso.length > 64) {
      return null;
    }
    try {
      new Intl.DateTimeFormat("en-US", { timeZone: fuso });
      return fuso;
    } catch (e) { return null; }
  }
  function agoraNaRadio(config, agora) {
    agora = agora || new Date();
    var pedido = config ? config.fusoRadio : undefined;
    var fuso = fusoRadioValido(pedido);
    var invalido = (pedido !== undefined && pedido !== null &&
                    pedido !== "" && !fuso) ? String(pedido) : null;
    if (!fuso) { fuso = FUSO_RADIO_PADRAO; }
    var partes = {};
    var fmt = new Intl.DateTimeFormat("en-US", {
      timeZone: fuso, hourCycle: "h23",
      year: "numeric", month: "2-digit", day: "2-digit",
      hour: "2-digit", minute: "2-digit", second: "2-digit"
    });
    var lista = fmt.formatToParts(agora);
    for (var i = 0; i < lista.length; i++) {
      partes[lista[i].type] = lista[i].value;
    }
    var hora = parseInt(partes.hour, 10) % 24;
    return {
      ano: parseInt(partes.year, 10),
      mes: parseInt(partes.month, 10),
      dia: parseInt(partes.day, 10),
      hora: hora,
      minuto: parseInt(partes.minute, 10),
      segundo: parseInt(partes.second, 10),
      segundos: hora * 3600 + parseInt(partes.minute, 10) * 60 +
        parseInt(partes.second, 10) + agora.getMilliseconds() / 1000,
      fuso: fuso, fusoInvalido: invalido
    };
  }

  function itemAtual(config, grade, agora) {
    agora = agora || new Date();
    var naRadio = agoraNaRadio(config || {}, agora);
    var linha = construirLinhaDoTempo(config, grade,
      naRadio.ano, naRadio.mes, naRadio.dia);
    var resultado = buscarItem(linha, naRadio.segundos);
    resultado.linha = linha;
    resultado.agoraRadio = naRadio;
    resultado.bloco = blocoEm(config || {}, naRadio.ano,
      naRadio.mes, naRadio.dia, naRadio.segundos);
    return resultado;
  }

  /* Pontos de entrada exportados que recebem config/grade
   * sanitizam uma vez (v3.0.8); as chamadas internas usam as
   * funcoes diretas sobre o dado ja sanitizado, sem retraversar
   * a grade a cada item da linha. */
  var api = {
    PASTAS: PASTAS,
    JANELA_SUPRESSAO_HORA_SEGUNDOS: JANELA_SUPRESSAO_HORA_SEGUNDOS,
    PADROES: PADROES,
    BLOCOS_PADRAO: BLOCOS_PADRAO,
    BLOCOS_MAX: BLOCOS_MAX,
    INSERCOES_MAX: INSERCOES_MAX,
    EVENTOS_MAX: EVENTOS_MAX,
    PASSOS_MAX_POR_EVENTO: PASSOS_MAX_POR_EVENTO,
    PASSOS_TOTAL_MAX: PASSOS_TOTAL_MAX,
    LINHA_MAX_ITENS: LINHA_MAX_ITENS,
    TETOS: TETOS,
    /* Tabela canonica v3.2.2 (ver CAMPOS_GRADE_AUTOMATICA):
     * Resumo/GUI conferem faixa/inteiro/padrao por aqui. */
    TABELA_VALIDACAO: CAMPOS_GRADE_AUTOMATICA.map(
      function (spec) {
        return { campo: spec[0], tipo: spec[1],
          minimo: spec[2] === undefined ? null : spec[2],
          maximo: spec[3] === undefined ? null : spec[3],
          padrao: PADROES[spec[0]] === undefined
            ? null : PADROES[spec[0]] };
      }),
    FUSO_RADIO_PADRAO: FUSO_RADIO_PADRAO,
    agoraNaRadio: function (config, agora) {
      return agoraNaRadio(sanitizarDocumento(config, SPEC_CONFIG, "config"), agora);
    },
    hashTexto: hashTexto,
    embaralhar: embaralhar,
    blocoEm: function (config, ano, mes, dia, segundosDoDia) {
      return blocoEm(sanitizarDocumento(config, SPEC_CONFIG, "config"),
        ano, mes, dia, segundosDoDia);
    },
    construirLinhaDoTempo: function (config, grade, ano, mes, dia) {
      return construirLinhaDoTempo(
        sanitizarDocumento(config, SPEC_CONFIG, "config"),
        sanitizarDocumento(grade, SPEC_GRADE, "grade"),
        ano, mes, dia);
    },
    buscarItem: buscarItem,
    itemAtual: function (config, grade, agora) {
      return itemAtual(sanitizarDocumento(config, SPEC_CONFIG, "config"),
        sanitizarDocumento(grade, SPEC_GRADE, "grade"), agora);
    },
    todasMusicas: function (grade) {
      return todasMusicas(
        sanitizarDocumento(grade, SPEC_GRADE, "grade")).slice();
    },
    eventosDoDia: function (config, grade, ano, mes, dia) {
      return eventosDoDia(sanitizarDocumento(config, SPEC_CONFIG, "config"),
        sanitizarDocumento(grade, SPEC_GRADE, "grade"), ano, mes, dia);
    },
    normalizarCaminho: normalizarCaminho,
    normalizarPasta: normalizarPasta,
    poolPasta: function (grade, pasta) {
      return poolPasta(sanitizarDocumento(grade, SPEC_GRADE, "grade"),
        pasta).slice();
    },
    resolverPasta: function (grade, pasta) {
      var resolvido = resolverPasta(
        sanitizarDocumento(grade, SPEC_GRADE, "grade"), pasta);
      return { pool: resolvido.pool.slice(),
               canonica: resolvido.canonica };
    },
    poolDoBloco: function (grade, pasta) {
      return poolDoBloco(sanitizarDocumento(grade, SPEC_GRADE, "grade"),
        pasta).slice();
    },
    arquivoHoraCerta: function (grade, hora, minuto) {
      return arquivoHoraCerta(
        sanitizarDocumento(grade, SPEC_GRADE, "grade"), hora, minuto);
    },
    sinalHoraCerta: function (grade) {
      return sinalHoraCerta(
        sanitizarDocumento(grade, SPEC_GRADE, "grade"));
    },
    poolVinhetaAutomatica: function (grade) {
      return poolVinhetaAutomatica(
        sanitizarDocumento(grade, SPEC_GRADE, "grade")).slice();
    },
    /* App marca config/grade ja normalizados: chamadas
     * repetidas nao resanitizam (ver documentosMarcados). */
    marcarDocumentoConhecido: function (valor, documento) {
      if (documento === "config") {
        return marcarDocumentoConhecido(valor, SPEC_CONFIG);
      }
      if (documento === "grade") {
        return marcarDocumentoConhecido(valor, SPEC_GRADE);
      }
      if (documento === "programacao") {
        return marcarDocumentoConhecido(valor, SPEC_PROGRAMACAO);
      }
      return false;
    },
    normalizarInsercoes: function (config, grade) {
      return normalizarInsercoes(
        sanitizarDocumento(config, SPEC_CONFIG, "config"),
        sanitizarDocumento(grade, SPEC_GRADE, "grade"));
    },
    /* v3.2.0: opcoes resolvidas (bloco > config > padrao,
     * legado do sinal) para Resumo/previa conferirem o
     * mesmo que o motor toca. */
    resolverOpcoes: function (config, bloco) {
      var configLimpo = sanitizarDocumento(config, SPEC_CONFIG,
        "config");
      var blocoLimpo = bloco
        ? sanitizarDocumento({ blocos: [bloco] }, SPEC_CONFIG,
            "config").blocos[0]
        : null;
      return resolverOpcoes(configLimpo, blocoLimpo);
    },
    artistaDoArquivo: artistaDoArquivo,
    poolPastasNovas: function (grade, canonicaPeriodo) {
      return poolPastasNovas(
        sanitizarDocumento(grade, SPEC_GRADE, "grade"),
        canonicaPeriodo).slice();
    },
    poolVinhetaPasta: function (grade, pastaEscolhida) {
      var resolvida = resolverVinheta(
        sanitizarDocumento(grade, SPEC_GRADE, "grade"),
        pastaEscolhida);
      return { pool: resolvida.pool.slice(),
               canonica: resolvida.canonica,
               padrao: resolvida.padrao };
    },
    /* Diagnostico de relaxamento da repeticao minima:
     * mesmo objeto nao enumeravel da linha (null sem
     * repeticao ligada). Resumo/previa detectam por aqui
     * ou por linha.diagnosticoRepeticao. */
    diagnosticoRepeticao: function (linha) {
      return (linha && linha.diagnosticoRepeticao) || null;
    },
    /* v3.2.1: invalidos/cortes nomeados igual ao app
     * (Resumo/previa consomem sem recalcular) e repeticao
     * efetiva por bloco com a fonte da sobrescrita. */
    validarConfig: function (config) {
      return validarConfigInterno(
        sanitizarDocumento(config, SPEC_CONFIG, "config"));
    },
    diagnosticoConfig: function (linha) {
      return (linha && linha.diagnosticoConfig) || null;
    },
    opcoesRepeticaoPorBloco: function (config) {
      return opcoesRepeticaoPorBlocoInterno(
        sanitizarDocumento(config, SPEC_CONFIG, "config"));
    }
  };

  global.RADIO_MOTOR = api;
  if (typeof module !== "undefined" && module.exports) module.exports = api;
})(typeof window !== "undefined" ? window : globalThis);
