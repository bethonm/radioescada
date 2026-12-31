/* config.js - Edite aqui (Radio GitHub Automatica v3.2.2). Abrir/editar
 * este arquivo NAO grava nada sozinho.
 *
 * A grade de arquivos (grade.js) muda quando voce roda
 * Montar_Programacao.pyw e clica em "Gerar grade.js" (ou --gerar),
 * OU sozinha no GitHub: o workflow .github/workflows/gerar-grade.yml
 * roda a ferramenta a cada envio que mexa em MP3/slides/config/
 * programacao/grade/ferramenta em main/master (ou Run workflow)
 * e commita a grade nova. Pasta nova
 * enviada ao GitHub entra na GRADE sozinha; ela so TOCA sozinha se
 * houver regra para ela (bloco, insercao abaixo, evento, vinhetas/
 * padrao ou comerciais/). Ler nao e tocar sem regra.
 *
 * RADIO VIRTUAL SINCRONIZADA: nao ha servidor/stream 24h. O
 * navegador de cada ouvinte calcula a programacao pelo FUSO FIXO
 * DA RADIO (fusoRadio abaixo, padrao America/Fortaleza) e entra
 * no meio do item que esta tocando: todos ouvem a MESMA
 * programacao no mesmo instante, em qualquer lugar. O clique
 * inicial no play e exigido pelo navegador. Detalhes e limites
 * no MANUAL.txt.
 *
 * Campo com tipo errado nao mata o app: o campo/regra invalida e
 * ignorado com aviso no console do navegador nomeando o campo
 * (vale o padrao/nivel seguinte; "false" em texto NAO e false
 * nem liga em silencio, fracao em campo inteiro (15.9, nao
 * trunca), texto ("quinze") e true tambem nao convertem: sao
 * invalidos nomeados). Validacao unica: motor/app, Resumo e
 * GUI recusam igual, inclusive valor abaixo do minimo (nao
 * sobe sozinho para o minimo). Na GUI, salvar invalido so
 * com confirmacao explicita: grava como esta (nao torna
 * valido); sem confirmar, nada grava.
 * Campo desconhecido (fora dos campos deste modelo) e omitido
 * na leitura com aviso agregado; o app NAO apaga nem reescreve
 * este arquivo - o campo continua aqui ate voce apagar.
 * Tetos iguais no app e no motor: minutos da marca lista de
 * ate 1.000 entradas (valem 0-59 unicos), quantidade de
 * sinal/hora 0-99, comerciaisPorIntervalo 1-99, vinhetaACada
 * 0-999, janelas 0-86400 s, supressao 0-1440 min,
 * espacamento 0-999 musicas, repeticao minima 0-10080 min,
 * vinhetaPasta ate 1.000 caracteres. Acima do teto corta no
 * teto com aviso nomeando; abaixo do minimo e invalido
 * nomeado (vale o padrao/nivel seguinte).
 * Arquivo com nome invalido (caractere quebrado/surrogate no
 * nome) e pulado na geracao, nomeado no aviso, e o app avisa
 * sem cair: nao toca ate o dono renomear com nome valido e
 * gerar/enviar de novo.
 * Troca do exemplo: nome/slogan/redes/slides aqui, logo/
 * logo.png, icons/icon-192.png + icons/icon-512.png (exemplo;
 * mesmos nomes/tamanhos), name/short_name no manifest e
 * <title> do index.html.
 */
window.RADIO_CONFIG = {
  nome: "Sua Radio",
  slogan: "",
  mostrarNomeSlogan: false, /* nome/slogan ja vao na logo; true mostra texto */

  /* Cores SO aqui (sem painel de cores no app). Contraste alto
   * de proposito. fundo tambem sincroniza o theme-color da
   * pagina; cor invalida avisa nomeando e nao aplica. */
  cores: {
    fundo: "#0b1220",
    fundoCartao: "#131e33",
    texto: "#f5f7fa",
    textoSuave: "#c3cede",
    destaque: "#ffb703",
    destaqueTexto: "#1a1200",
    borda: "#2c3d5c"
  },

  /* Fuso fixo da radio: a programacao ao vivo sincronizada segue
   * ESTE fuso para todos os ouvintes (nao o relogio de quem
   * ouve). Fuso IANA; invalido avisa e volta ao padrao
   * America/Fortaleza. Offset fixo de Fortaleza e "-03:00"
   * (UTC-3); "+03:00" seria outro fuso - prefira o nome IANA. */
  fusoRadio: "America/Fortaleza",
  autoplay: false,        /* padrao desligado; ouvinte pode ligar no app */
  volumePadrao: 0.9,      /* 0 a 1 */
  slidesSegundos: 8,      /* troca de slide (se houver slides/) */

  /* Redes opcionais: vazio = botao nao aparece. Cole o link
   * completo (http://, https://, mailto: ou tel:; javascript:,
   * ftp:// e link sem esquema tipo www.exemplo.com sao
   * recusados nomeando a rede, sem botao). Rede nova: acrescente a chave aqui (ex.:
   * tiktok: "https://...") que o botao aparece na ordem e
   * caixa escritas; conhecidas mantem o rotulo conhecido.
   * Teto de 50 botoes, resto ignorado com aviso. */
  redes: {
    whatsapp: "",
    youtube: "",
    instagram: "",
    facebook: "",
    site: ""
  },

  /* ---- Eventos programados ----
   * Horario + sequencia de passos (pasta/arquivo/sinal/hora/vinheta/
   * comercial) ficam no programacao.js, editavel na aba Programacao
   * do Montar_Programacao.pyw. Sem eventos, vale so a grade abaixo.
   * Passo hora-certa fala o minuto exato do evento (07:05 -> 0705);
   * sem arquivo daquele minuto (nem HHMM, nem 12h, nem legado),
   * o passo fica em silencio (pulado, sem fala substituta). */

  /* ---- Grade automatica (entre eventos / sem eventos) ---- */
  vinhetaACada: 3,                    /* 1 vinheta a cada N musicas; 0 desliga.
                                         Rotacao padrao: MP3 direto em
                                         vinhetas/ + vinhetas/padrao/
                                         (outras subpastas so por
                                         evento/insercao/vinhetaPasta) */
  vinhetaPasta: "",                   /* vazio = rotacao padrao acima;
                                         pasta da grade (ex.:
                                         "vinhetas/educativos") vira a
                                         rotacao da vinheta automatica
                                         e do passo vinheta. Pasta
                                         vazia/inexistente: vinheta
                                         automatica nao toca (avisa no
                                         console), sem cair na padrao */
  espacamentoInsercaoVinhetaMusicas: 1, /* musicas entre insercao/
                                         vinheta automatica, qualquer
                                         combinacao/sentido; >= 1
                                         nada cola; 0 = insercao e
                                         vinheta podem colar */
  comerciais: true,                   /* false desliga o comercial
                                         automatico (bloco pode religar) */
  comerciaisMinutos: [15, 30, 45],    /* marcas de comercial em cada hora;
                                         aceita 0 (coincide com sinal/
                                         hora e toca depois deles) */
  comerciaisPorIntervalo: 2,          /* quantos comerciais por marca */
  comerciaisModo: "aguardar",         /* "aguardar": musica termina e o
                                         comercial entra atrasado ate a
                                         janela; alem, pula a marca.
                                         "cortar": corta a musica na
                                         marca */
  janelaComercialSegundos: 300,       /* atraso maximo aceito; alem, pula a marca */
  /* ANTES DE DIVULGAR (conteudo atual): o sinal em uso e
   * hora-certa/Hora.mp3, tom de 1,36 s sem fala (confira de
   * ouvido se e o sinal mesmo; se nao for, ponha o sinal
   * certo como hora-certa/sinal.mp3). Os arquivos
   * 0108-0115 foram substituidos na v3.1.5 por fala gerada
   * certa de 1:08 a 1:15, conferida por transcricao; a voz
   * gerada pode diferir do conjunto - ouvir e, se destoar,
   * regravar na voz do conjunto. Detalhe no MANUAL.txt e
   * em hora-certa/LEIA-ME.txt. */
  /* Sinal e hora certa sao marcas INDEPENDENTES: cada um
   * nos minutos dele, com quantidade/modo/janela proprios.
   * Fala e a do minuto exato da marca (:30 fala HH30; 13-23
   * sem arquivo mapeia para 01-11). Prioridade em marca
   * coincidente: sinal/hora (ordem sinalHoraOrdem) >
   * comercial > insercao/vinheta. Modo "aguardar": musica
   * que termina ate a janela depois da marca termina e a
   * marca entra atrasada; alem da janela, corta na marca.
   * "cortar": corta sempre na marca. Atraso alem da janela
   * do tipo pula a marca. Sem os campos sinal* (config
   * antigo), o sinal segue horaCerta/modo/janela como na
   * v3.1.7 - neste modelo o sinal esta explicito: para
   * desligar os dois, ponha sinal:false E horaCerta:false. */
  sinal: true,
  sinalMinutos: [0],                  /* minutos do sinal em cada hora */
  sinalQuantidade: 1,                 /* repete o sinal N vezes; 0 nao toca */
  sinalModo: "aguardar",
  sinalJanelaSegundos: 180,
  horaCerta: true,
  horaCertaMinutos: [0],              /* minutos da fala em cada hora */
  horaCertaQuantidade: 1,
  horaCertaModo: "aguardar",
  horaCertaJanelaSegundos: 180,
  sinalHoraOrdem: "sinal-hora",       /* ou "hora-sinal" */
  supressaoSinalHoraMinutos: 10,      /* evento com sinal/hora suprime
                                         no maximo UMA marca automatica
                                         de cada tipo: a mais proxima
                                         do inicio dele, se estiver a
                                         ate N min (teto 1440), e so do
                                         mesmo dia do evento - N grande
                                         nao come o 00:00 do dia
                                         seguinte nem apaga o dia
                                         (23:55 com 1440 suprime so a
                                         marca mais proxima daquele
                                         dia/tipo, as demais tocam).
                                         N vale pelo bloco da hora da
                                         marca. 0 desliga (toca os
                                         dois). Tipos independentes:
                                         passo sinal so suprime o
                                         sinal automatico, passo
                                         hora-certa so suprime a
                                         fala. Comercial de evento:
                                         uma marca do mesmo dia, ate
                                         10 min antes ou colada ate
                                         5 min depois do inicio */
  repeticaoMinimaMusicaMinutos: 0,    /* 0 desliga. Musica automatica
                                         nao repete antes de N min,
                                         inclusive na virada do dia
                                         (a linha semeia com ontem;
                                         limite acima de 1 dia semeia
                                         ate 7 dias). Acervo pequeno
                                         relaxa sem buraco e o
                                         Resumo/previa mostram o
                                         relaxamento, com o da virada
                                         nomeado a parte */
  repeticaoMinimaArtistaMinutos: 0,   /* idem por artista de
                                         "Artista - Musica.mp3" ou
                                         "01 - Artista - Musica.mp3"
                                         (prefixo de faixa nao e
                                         artista; acento/caixa nao
                                         distinguem; sem " - " = sem
                                         artista) */
  pastasNovasNaRotacao: false,        /* true: pasta nova de musica
                                         (musicas/<nova>, pasta nova
                                         da raiz, com subpastas) entra
                                         na rotacao do bloco de
                                         periodo. Fora: chamadas,
                                         comerciais, vinhetas,
                                         hora-certa, subpasta de outro
                                         periodo e MP3 solto na raiz */

  /* ---- Insercoes automaticas por pasta (v3.0) ----
   * Qualquer pasta da grade pode entrar sozinha a cada N musicas.
   * Prioridade: sinal/hora > comercial > insercao/vinheta
   * (entre insercao e vinheta devidas, alternancia justa pelo
   * maior atraso relativo; empate: insercao antes da vinheta).
   * Espacamento entre insercao/vinheta:
   * espacamentoInsercaoVinhetaMusicas acima (padrao 1).
   * Sem repetir ate esgotar a pasta; mesmo dia = mesma ordem para
   * todos, dia seguinte muda. aCadaMusicas: inteiro >= 1, sem
   * teto; fracao (2.9) nao vira 2. Regra duplicada, pasta vazia/
   * inexistente/proibida ou regra ilegivel: ignorada com aviso no
   * console e no Resumo, sem travar. Alternancia justa: entre
   * insercoes/vinheta devidas vence quem esta mais atrasado em
   * relacao a propria cadencia, com credito de atraso: a taxa
   * de cada regra fica perto da nominal em qualquer ordem, e
   * aCadaMusicas 1 nao mata outra regra nem a vinheta (mas e
   * cadencia intensa e avisa, mesmo sozinha). Soma das taxas das
   * insercoes MAIS a da vinheta automatica acima de 1/musica
   * satura e avisa (taxa real menor). Com
   * espacamentoInsercaoVinhetaMusicas >= 1 (padrao), ha musicas
   * entre insercao e vinheta nos dois sentidos (nada colado);
   * com espacamento 0, insercao e vinheta podem colar. Musica de sequencia
   * explicita de evento nao conta para a cadencia (congela,
   * sem rajada depois; taxa do dia cai no bloco explicito).
   * Mantenha este arquivo na forma window.RADIO_CONFIG = {...};
   * e nada mais, para o Resumo da ferramenta ler com certeza.
   * Expressao, regex ou template com ${} em qualquer campo
   * (mesmo sobrescrito por chave duplicada) faz o Resumo
   * declarar que nao leu com certeza - vale o console do app.
   * O Resumo valida as insercoes; nao valida o config inteiro.
   * Insercao em vinhetas/padrao/comerciais duplica a rotacao
   * automatica e avisa; pai+filho tambem avisa a sobreposicao.
   * Pai/filho (chamadas x chamadas/sub) e a mesma familia para
   * supressao/contador. Alias gospel = musicas/gospel: duplicada
   * avisa e vale a primeira.
   * Para desligar uma: apague a linha dela (ou a lista inteira).
   * Teto: ate 1.000 regras (valem as primeiras, resto ignorado
   * com aviso no app/Resumo). */
  insercoesAutomaticas: [
    { pasta: "chamadas", aCadaMusicas: 8 },
    { pasta: "vinhetas/educativos", aCadaMusicas: 12 }
  ],

  /* Blocos por horario e dia da semana (0=domingo ... 6=sabado).
   * pasta: madrugada | manha | tarde | noite | todas | pasta nova
   * (ex.: "forro" = musicas/forro, "chamadas", "musicas/gospel").
   * Por bloco da para sobrescrever QUALQUER campo da grade
   * automatica acima (vinhetaACada, vinhetaPasta,
   * espacamentoInsercaoVinhetaMusicas, comerciais e
   * comerciaisMinutos/PorIntervalo/Modo, janelaComercial,
   * sinal e sinalMinutos/Quantidade/Modo/Janela, horaCerta e
   * horaCertaMinutos/Quantidade/Modo/Janela, sinalHoraOrdem,
   * supressaoSinalHoraMinutos, repeticaoMinima*,
   * pastasNovasNaRotacao). Opcoes da marca valem pelo bloco
   * do inicio da hora dela.
   * Bloco que atravessa a meia-noite: inicio "22:00", fim "02:00"
   * (dias = dia em que o bloco COMECA). Lista de dias repetida
   * ou gigante (bloco e evento) e cortada para o conjunto
   * valido 0-6, com aviso, sem travar nem repetir o dia.
   * Teto: ate 1.000 blocos
   * (valem os primeiros, resto ignorado com aviso). */
  blocos: [
    { nome: "Madrugada", inicio: "00:00", fim: "05:00", dias: [0, 1, 2, 3, 4, 5, 6], pasta: "madrugada" },
    { nome: "Manha",     inicio: "05:00", fim: "12:00", dias: [0, 1, 2, 3, 4, 5, 6], pasta: "manha" },
    { nome: "Tarde",     inicio: "12:00", fim: "18:00", dias: [0, 1, 2, 3, 4, 5, 6], pasta: "tarde" },
    { nome: "Noite",     inicio: "18:00", fim: "24:00", dias: [0, 1, 2, 3, 4, 5, 6], pasta: "noite" }
  ]
};
