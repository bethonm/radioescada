# -*- coding: utf-8 -*-
"""Montar_Programacao.pyw v3.2.2 - Radio + grade automatica + eventos.

v3.2.1: tipo errado no config nao converte em silencio em
lugar nenhum (GUI nomeia o campo e so salva invalido com
confirmacao explicita, Resumo = motor nos invalidos/tetos
com truncamento nomeado, "false" em texto avisa e nao
inverte); supressao de sinal/hora/comercial de evento e
uma marca so, a mais proxima, mesmo dia; repeticao minima
semeia a virada e nomeia o relaxamento de virada; artista
normaliza acento/caixa e prefixo de faixa; redes livres na
ordem/caixa escritas com URL perigosa recusada; fechar com
programacao e config sujos pergunta e salva os dois;
detector de workflow cobre ignore/destino e rota D nomeia
so o MANUAL/PASSO rastreado.

v3.2.0: abas novas "Radio/aparencia" e "Grade automatica" editam
TODO o config.js (nome/slogan/logo/manifest/titulo sincronizados
num lugar so, redes livres, fuso IANA, cores, blocos e insercoes
CRUD, vinheta/comerciais/sinal/hora/repeticao/pastas novas);
editar NAO grava sozinho - SALVAR CONFIGURACAO grande sempre
visivel grava com backup, Recarregar, Restaurar padrao,
indicador de nao-salvo, previa da linha do dia pelo motor via
node quando disponivel (senao declara), validacao nomeando o
campo, campos desconhecidos preservados no round-trip e
comentarios NAO preservados (declarado no arquivo gravado;
original no backup). Resumo le os campos novos (sinal/hora/
repeticao com relaxamento de acervo pequeno nomeado,
pastasNovasNaRotacao tipo errado avisa). Fechamentos de classe:
sonda de nome REAL liberado + negacao especifica caixa
alternada, linha ! estranha e teto de leitura do .gitignore,
midia exata com nome de segredo por desenho e conteudo de
pasta-midia barrado no .gitignore, workflow
representantes completos/BRANCH env cruzado/if falso composto,
fuso aliases completos do Intl + incerteza de regiao conhecida
sem afirmar, index/manifest/PNG presente-mas-inutil de verdade
e MANUAL/PASSO rastreado (rota D) nomeado.

So biblioteca padrao do Python (sem instalar nada).

- GUI (duplo clique), aba Programacao: eventos por horario com sequencia
  de passos na ordem escolhida (pasta qualquer, arquivo especifico pelo
  nome, sinal de hora, hora certa, vinheta, comercial; quantidade ou
  "ate o proximo evento"). Modelo editavel: 07:05 vinhetas/padrao -> sinal ->
  hora-certa -> manha -> vinhetas -> manha ate o proximo; 07:35
  comerciais. Editar na GUI NAO grava nada: programacao.js so muda ao
  clicar em "Salvar programacao" (backup datado em backups/, validacao
  fail-closed nomeando evento/passo errado, sem gravar por cima da boa).
- GUI, aba Grade e previa: Gerar grade.js / Resumo / Previa local.
  grade.js so muda ao clicar em "Gerar grade.js" (backup datado).
- CLI (teste/automacao):
    python Montar_Programacao.pyw --resumo
    python Montar_Programacao.pyw --gerar
    python Montar_Programacao.pyw --validar-programacao
    python Montar_Programacao.pyw --resumo --base C:\\caminho\\da\\radio

Duracao MP3: parser proprio de frames MPEG (ressincroniza apos lixo e
AVISA bytes ignorados/truncamento); se o ffprobe existir no PC, confere a
duracao de cada arquivo e avisa divergencia; se o parser falhar, usa o
ffprobe como reserva (tudo declarado no resumo).

Grade vazia (nenhuma musica valida): gerar RECUSA e nao sobrescreve a
grade.js anterior, nem cria backup.

Pasta nova de musicas (ex.: musicas/gospel/, louvores/, inclusive so
com subpastas) entra na grade de ponta a ponta: varredura, resumo,
passo de evento e motor. Passo de pasta vazia/inexistente e pulado
(nunca cai para "todas as musicas"); so a pasta do BLOCO automatico
vazia usa as outras, como declarado no MANUAL. Pastas que nao sao
audio da programacao (backups/, hora-certa/, slides/, icons/, logo/,
.git/) sao recusadas como passo, nomeando evento/passo. Caminhos sao
normalizados ("musicas//manha", "./musicas/./manha/" viram
"musicas/manha"). programacao.js plantado/quebrado (null, tipo
errado) nao derruba GUI nem resumo: erro nomeado, fail-closed.

v1.4 (auditoria 2026-12-28, itens da ferramenta): atalho/link/
junction e subpasta proibida aninhada (musicas/.git) ficam FORA da
grade com aviso nomeando, e o passo recusa igual; previa local so
serve lista branca publicavel (sem backups/.git/ferramenta/LEIA-ME,
sem listagem, com defesa de Host); MP3 invalido grande nao congela
(busca rapida de sync com teto declarado + cache de duracao por
arquivo); Salvar/Gerar/Resumo fora da thread da GUI com progresso e
Cancelar, fechar durante pergunta e cancela, salvar bloqueado
durante gerar/resumo e edicao no meio marca o resumo defasado;
backup com microssegundos+contador e tmp seguro (mkstemp, erro
limpa o tmp); resumo avisa arquivo >100 MB em qualquer lugar do
projeto e nota de contagem pai/filho; evento inativo quebrado nao
bloqueia salvar os ativos (aviso nomeando, preservado como veio);
LEIA-ME-*.mp3 e audio e toca; CLI recusa duas operacoes e --gerar/
--resumo com programacao invalida sai com rc != 0.
v1.5 (residuais da reauditoria da v1.4): pasta-mae atalho/link
(musicas/ inteira, vinhetas/, comerciais/, hora-certa/...) nao entra
na grade em nenhuma categoria, com o mesmo aviso nomeando; evento
inativo: estrutura (horario/tipos/dias/quantidade) sempre valida e
recusa nomeando - nunca salva arquivo que nao rele -, conteudo
(pasta/arquivo inexistente) do inativo continua aviso sem bloquear
os ativos; parser MP3 em fluxo (mmap, sem ler arquivo gigante para a
memoria), busca de sync em C, avisos de lixo agregados e Cancelar
responsivo dentro do arquivo e do ffprobe.
v1.6 (residuais da reauditoria da v1.5): teto global de candidatos
de ressincronizacao no MP3 segmentado candidato-denso, com
progresso % dentro do arquivo; corrida fechar x dialogo tratada
(operacao terminando durante o dialogo de fechar e X durante
qualquer dialogo modal, sem iniciar operacao nova).
v1.7 (3 residuais da reauditoria da v1.6): base "ate o proximo
evento" de vinheta/comercial nao-vazia zera o contador E suprime a
marca (cruzado); progresso do MP3 limitado por tempo e % inteiro,
com a GUI coalescendo (sem flood de callbacks); dialogo de fim do
salvar nunca abre por cima de dialogo aberto (adia ate ele fechar
ou desiste se o fechamento ja foi confirmado).
v1.8 (ultimo medio + medio-baixo da reauditoria da v1.7): a
CONTINUACAO do salvar (gerar depois / fechar depois) espera o
dialogo diferido e o X registrado e respeita a resposta: "Nao =
continuar na janela" cancela o fechar-depois e so entao o gerar
comeca (nunca durante o dialogo de fechar, nunca janela destruida
sob dialogo aberto); MP3 solto na raiz como arquivo especifico
entra explicito na lista branca (MANUAL/PASSO/PDF) e o salvar avisa
nomeando que ele sobe junto.
v1.9 (timing da reauditoria da v1.8): "Nao = continuar na janela"
respondido DURANTE o salvar, antes de ele terminar, tambem cancela
o fechar-depois - a geracao do fechar e capturada no INICIO do
salvar, nao no fim. Salvar pedido com dialogo diferido ainda aberto
fica agendado e comeca quando o dialogo fechar (nunca some em
silencio); clique Gerar/Resumo nesse intervalo avisa no status.
v2.0 (2 medios da reauditoria da v1.9): arquivo especifico de
hora-certa/ suprime a hora automatica mais proxima (proximidade,
igual ao passo Sinal/Hora certa); service worker cai para a
ultima casca boa do cache tambem em erro HTTP online (404/500),
sem cachear o erro.
v3.0 (profissional, pastas novas de Jose): hora-certa HHMM.mp3
(0000-2359) em grade.horaCerta.minutos, minuto exato no evento e
HH00 na virada, mapeamento relogio 12h sem 13-23, legado
sinal/hora-00..23 mantido e hora.mp3 como candidato a sinal COM
aviso para conferir de ouvido; cobertura e duplicados exatos em
aviso agregado (sem enxurrada); rotacao automatica de vinheta so
vinhetas/*.mp3 diretos + vinhetas/padrao/** (outras subpastas so
evento/insercao, aviso no resumo); insercoes automaticas do
config lidas/validadas no resumo; gerar IDEMPOTENTE (grade igual
ignorando geradoEm nao reescreve nem cria backup - o GitHub
Actions nao entra em loop nem commita diff vazio).
v3.1.7: sondas do .gitignore em caixa mista no nome e na
extensao (negacao POSIX ![[:upper:]]ENHA.txt nao libera
segredo em silencio) e faixa invertida [t-a] igual ao git
(casa so o primeiro caractere); linha do fuso no Resumo em
incerteza nao afirma fuso e validacao igual ao Intl
(aliases Brazil/East, US/Eastern e offset ate 23:59);
detector de workflow cobre evasoes (paths negados, actor
fora do if, [skip ci] so em echo/comentario, destino main
em repo master, permissions {} no job); index/manifest/PNG
presentes mas inuteis nomeados (comentario nao conta como
script, manifest sem nome/icons, PNG truncado sem IEND).
v3.1.6: Resumo declara fusoRadio pelo mesmo parser literal do
config (comentario/duplicada/template puro/espacos/minusculo/
offset +03:00 iguais ao motor/app; concatenacao/expressao =
incerteza nomeada, nunca fuso confiante errado); detector do
workflow confere paths **/*.mp3 em todas as caixas, slides em
caixa mista e grade.js, e destino literal de checkout/push
(ref dev / HEAD:dev avisa nomeando); matcher collating
[[.a.]]/[[=a=]] igual ao git (git nao tem collating: classe
literal, primeiro ] fecha); index.html presente mas inutil,
slides/.nojekyll ausentes e arquivo extra em .github nomeados.
v3.1.5: classe POSIX do matcher igual ao git (token [:nome:] inteiro, [:^nome:] invalida nao casa nada, classe nunca casa ':'/'/'), negacao POSIX nao libera segredo em silencio; inteiro gigante na programacao vira erro nomeado sem traceback; workflow quebrado avisa tambem permissions/paths MP3/actor/skip-ci/commit/push/force/persist-credentials/BRANCH/cancel/timeout; tamanho = staged com tracked em pasta barrada (irmao nao rastreado nao conta); ausencia/inutil nomeado (config/programacao/app/motor/style/sw/grade, icone/logo pasta/vazio/nao-PNG, manifest icons); linha de insercoes do Resumo com teto; MP3 na grade que nao sobe nomeado; 0108-0115 da hora-certa substituidos por fala certa gerada (voz pode diferir do conjunto, ouvido decide).
v3.1.4: sondas de eficacia do .gitignore cobrem plural/
separador/caixa/acentos de todas as classes e legitimos
(png/css/sw.js/manifest/logo/icons/slides) - negacao
!senhas*/!tokens*/!auth-*/!env-* vira ineficaz nomeando
sonda/linha; segredo JA RASTREADO (tracked) nomeado no
Resumo e tamanho espelhando o staged real (tracked +
.git/info/exclude); caminho/nome longo na validacao vira
erro nomeado sem traceback com log truncado+total; teto
total de passos TRUNCA a validacao antes (corte avisado)
e passo sinal/hora resolve por cache (massa rapida);
workflow semanticamente quebrado avisado (sem push,
branches dev, jobs vazio, if false, run echo, YAML
quebrado) com leitura completa com teto (comentario
grande nao engana); legitimo barrado nomeado;
programacao.js so vale na forma literal (codigo fora =
fail-closed nomeado) e JSON profundo nomeado em
programacao/manifest/grade; saturacao sempre visivel;
icone/logo/manifest/index ausentes nomeados; classe
POSIX no matcher, MANUAIS/manual.docx barrados,
duplicadas agregadas, grade vazia GUI sem "Pronto".
v3.1.3: GUI Resumo/Gerar valida a programacao igual a CLI
(pares agregados com total, status nao diz Pronto com programacao
invalida, Gerar recusa sem gravar grade quebrada, log com teto);
.gitignore da raiz conferido por EFICACIA com nomes-sonda
(negacao posterior ou padrao inutil que deixa senha/.env subir
avisa nomeando a linha responsavel; tamanho espelha o staged);
.git falso/quebrado (gitdir quebrado, symlink p/ pasta comum,
.git so com config/HEAD) nao e repo: conteudo sobe no git add -A,
entra na grade/tamanho e avisa nomeando - so repo VALIDO e
embutido fora da grade; .GIT/.Git outra caixa nomeado (com
arquivo dentro trava o git add); workflow ausente/caixa
errada/link/quebrado avisa que a automacao nao roda; linha do
dia/texto_programacao com teto agregado no inicio, teto de
eventos/passos na validacao, saturacao priorizada no teto de
avisos do Resumo, perto <5 min atravessando a meia-noite,
surrogate em titulo/config/evento e icone/logo com caixa
errada avisados nomeando.
v3.1.2: validacao de eventos sem enumerar pares (mesmo horario/
menos de 5 minutos contam por agrupamento horario+dias, exemplos
com teto + total exato, erros/avisos agregados com teto em
validar/Resumo/GUI/workflow, rc preservado); pasta copiada com
.git dentro (repo embutido) fora da grade/tamanho com aviso
nomeando "apague o .git de dentro de X"; .gitignore da raiz
ausente/outra caixa/divergente avisado nomeando e tamanho do
site espelhando o .gitignore real (ausente = sem padroes, segredo
sobe); .github como arquivo/symlink em qualquer nivel/caixa
barrado (so o workflow da raiz sobe); icones de exemplo
icon-192/512 conferidos por hash no Resumo igual a logo;
separadores auth/env fora de [._-] e variantes .aws/.ssh/.bak2/
.com/.gitmodules/MANUAL.txt com espaco barrados no .gitignore e
no espelho (CNAME declarado: so dominio proprio).
v3.1.1: dias gigante/repetido cortado para dias unicos 0-6 com
aviso agregado no app/motor/Resumo; nome de arquivo com bytes
invalidos (surrogate) fora da grade nomeado sem traceback, app
avisa sem cair no slide/play; avisos duplicada/invalida e fontes
da saturacao agregados com teto; segredo NFD barrado; tamanho
conta symlink igual ao git; docs publicar repo vazio sem
inicializar/Keep this code private/push recusado e icones no
checklist (gate automatico dos icones veio na v3.1.2).
v3.1.0: pasta constructor/__proto__ entra na grade e a grade.js
grava __proto__ como chave computada (["__proto__"], chave
propria no JS, sem poluir prototipo; reler a grade atual entende
o formato e gerar de novo continua idempotente; grade sem
__proto__ sai byte a byte igual); avisos pai+filho do Resumo
agregados (primeiros 20 exemplos na mesma ordem + total exato
de pares e omitidos, contagem por ancestrais sem enumerar
pares); parser do Resumo linear nos caminhos quentes (numero
sem copiar o resto do texto, string/template/identificador
ASCII em bloco, comentario sem copiar trecho, anterior do "/"
em O(1)) com tetos nomeados de tamanho/tokens/nos do config -
acima do teto o Resumo declara incerteza nomeando o teto, sem
afirmar regra errada; credencia/autenticacao/confidencial
com acento circunflexo/cedilha (e plurais) barram
no .gitignore e no espelho, midia legitima continua subindo.
v3.0.9: Proxy/getter herdado nao mata app/motor (sanitizador
sempre copia para dado simples proprio, campo herdado omitido
com aviso no app); saturacao por cobertura de intervalos com
horario pre-parseado e indice de pastas (sem quadratica);
tetos de 1.000 blocos e 1.000 regras de insercao iguais no
app/motor/Resumo, com aviso nomeando o corte; auth colado
(auths/auth2/myauth) barra no .gitignore e no espelho, author
continua subindo.
v3.0.8: keyword escapada em qualquer posicao fora de chave de
objeto (th\\u0069s. no prefixo) = incerteza declarada, igual
ao SyntaxError do navegador (window/self/globalThis escapados
valem, sao identificador); fracao impressa igual ao JS
(0.00001, nao 1e-5); ordem da fonte de saturacao com nome
astral igual ao sort do app (UTF-16); chave U+2E2F crua ou
escapada = incerteza (nao e identificador no JS); aviso de
exemplo confere nome normalizado, manifest.webmanifest e
logo pelo hash da logo de exemplo; auth/oauth no .gitignore
e no espelho conferidos executando git real (fuzz espelho x
git check-ignore sem divergencia: auth-foo/x-auth-foo/
auth.mp3/grade-1x.js barram, grade-.js/author.txt sobem).
v3.0.7: numero do config vira double JS em qualquer base
(hex/octal/binario/octal legado enorme = Infinity, regra
invalida avisada igual ao app, Resumo nunca crasha; precisao
double 0x20000000000001 = 9007199254740992); .gitignore e
espelho de tamanho barram confidenciais (plural), backup no
nome, auth/oauth e executavel .cmd/.msi/.vbs/.sh/.dll, pasta-pai
com nome barrado (pasta.zip/) exclui o conteudo e env.txt sobe
(espelho = git); saturacao igual ao app com vinhetaACada
undefined no bloco (usa o geral), horario de bloco so com
digito ASCII (Unicode nao le, igual ao app), vinheta a cada 1
avisa intensa mesmo sem lista de insercoes e nome de bloco
astral trunca igual ao slice do JS sem surrogate solto; Resumo
avisa nome/logo de exemplo e aviso de caixa nao lista a pasta
exata; LEIA-ME de vinhetao/spot saida nomeiam a pasta com
acento, que e a grafia que toca.
v3.0.6: parser de string/template igual ao JS (par de
surrogates \\ud83d\\ude00 = emoji, continuacao de linha com
U+2028/U+2029, surrogate solto = incerteza declarada),
comentario HTML <!-- e --> no inicio da linha, prologo de
diretivas repetido e octal legado sloppy (\\143, 010) lidos
igual ao navegador (com "use strict" = incerteza); saturacao
do Resumo e do app somando o PIOR bloco aplicavel de
vinhetaACada (bloco sombreado nao conta), nomeando a fonte.
v3.0.5: parser do Resumo fail-closed TOTAL - expressao/template
com interpolacao/regex/shorthand/spread/computada/IIFE em QUALQUER
ocorrencia, mesmo sobrescrita por chave duplicada depois, derruba
para "nao consegui ler com certeza" (duplicada nao lava incerteza);
regex qualquer e template com ${} sao incerteza (nao se afirma
validacao semantica de regex); tokenizer estrito igual ao JS
(template nao e chave, identificador/keyword escapada, ASI sem ;
na mesma linha, numero 0x_8/0_1, U+2028/U+2029 encerram
comentario //, BOM e whitespace valido); saturacao do Resumo
soma a vinheta igual ao app; .gitignore caixa em .github/
__pycache__, .gitignore aninhado barrado+avisado (pode negar
padrao localmente: limite declarado), backup/*.bak/*.old/
passphrase/private-key/.netrc/confidencial/executaveis barrados.
v3.0.4: .gitignore forte em qualquer caixa/nivel (credenciais,
api key com espaco, chave, .env no meio, id_rsa no meio,
.github aninhado fora e so o workflow da raiz volta) com
promessa honesta nos docs; Resumo so afirma insercoes se o
config.js for exatamente a atribuicao de objeto literal puro
(codigo fora do literal, mutacao, let/const, funcao/if,
sintaxe invalida, octal/escape incompleto = "nao consegui ler
com certeza", nunca regra errada confiante); categorias
conhecidas reconhecidas sem diferenciar caixa no Linux/Actions
(Comerciais/, Vinhetas/Padrao/, Hora-Certa/, MUSICAS/MANHA/
mescladas com aviso, grade com caminho real); tamanho do site
espelhando git/lista branca nas variantes novas.
v3.0.3: Resumo le o config com parser de literal JS igual ao
app (JSON/template/regex/duplicada ultima/escape unicode),
.gitignore amplo contra segredo e _tamanho_site espelhando a
lista branca em qualquer nivel.
v3.0.2: Resumo le insercoesAutomaticas elemento a elemento
(ilegivel misturada avisa nomeando o indice, slogan/string nao
engana o parser, grafias JS 2.0/1e3/+3 e chave entre aspas,
alias gospel = musicas/gospel duplicada avisada igual ao app);
MP3 solto na raiz em qualquer caixa (.MP3/.Mp3) entra igual no
Windows e no runner Linux; tamanho do site sem __pycache__/
manuais/.github/.gitignore (identidade com o que publica).
"""
import argparse
import hashlib
import heapq
import copy
import json
import math
import mmap
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import threading
import unicodedata
from datetime import datetime
from pathlib import Path

VERSAO = "v3.2.2"
# Tetos anti-congelamento (v3.0.9), iguais no app e no motor:
# alem das primeiras 1.000 entradas de blocos/insercoesAutomaticas
# o resto e ignorado com aviso nomeando (Resumo e app).
BLOCOS_MAX = 1000
INSERCOES_MAX = 1000
# Tetos do parser do Resumo (v3.1.0): config legitimo tem poucos
# KB (1.000 blocos + 1.000 regras cabem com folga). Acima do teto
# o Resumo declara incerteza NOMEANDO o teto, sem afirmar regra
# errada nem travar - vale o console do app. Campo desconhecido
# gigante dentro do teto nao muda o diagnostico das regras.
TETO_CONFIG_CHARS = 4_000_000
TETO_CONFIG_TOKENS = 1_000_000
TETO_CONFIG_NOS = 600_000
# Avisos pai+filho do Resumo (v3.1.0): exemplos ate o teto, na
# mesma ordem de antes, + resumo com total exato/omitidos.
PAI_FILHO_EXEMPLOS_MAX = 20
# Tetos de exemplos nos avisos agregados do Resumo (v3.1.1):
# duplicados/invalidos/nomes invalidos mostram os primeiros
# exemplos + total exato e omitidos, sem inundar o texto.
# Fontes da saturacao: teto igual ao app (5 + "e mais N fonte(s)").
EXEMPLOS_RESUMO_MAX = 20
FONTES_SATURACAO_MAX = 5
# Erros/avisos da validacao e avisos exibidos no Resumo (v3.1.2):
# teto de exemplos verbatim + 1 linha agregada com total exato e
# omitidos. Pares de eventos contam por agrupamento, sem enumerar.
ERROS_EXEMPLOS_MAX = 20
AVISOS_RESUMO_EXIBIDOS_MAX = 50
# Tetos da linha do dia e da validacao (v3.1.3): 1.000 eventos
# validam rapido e agregado; acima do teto a validacao recusa
# nomeando total/teto (fail-closed, sem congelar GUI/CLI) e o
# texto mostra os primeiros eventos/passos + total/omitidos
# ja no inicio, nunca dezenas de milhares de linhas no log.
EVENTOS_MAX = 2000
PASSOS_EVENTO_MAX = 200
PASSOS_TOTAL_MAX = 20000
EVENTOS_TEXTO_MAX = 50
PASSOS_TEXTO_MAX = 20
CONTAGENS_RESUMO_MAX = 100
_DIAS_VALIDOS = frozenset(range(7))


def _ler_texto_teto(caminho, teto):
    """Texto do arquivo lendo no maximo teto+1 caracteres.

    HEAD/logo/manifest/index gigante nao entra inteiro na
    memoria so para conferir cabecalho/nome/hash (v3.1.5).
    Levanta OSError como read_text."""
    with open(caminho, encoding="utf-8", errors="replace") as arq:
        return arq.read(teto + 1)


def _tem_surrogate(texto):
    """Surrogate solto no texto (nome de arquivo com bytes que
    nao sao UTF-8 valido chega assim via surrogateescape, ex.:
    ED A0 BD.mp3; JSON com \\ud83d solto idem). Nome assim nao
    grava em UTF-8 nem vira URL certa no GitHub."""
    return isinstance(texto, str) and any(
        0xD800 <= ord(c) <= 0xDFFF for c in texto)


def _nome_seguro(texto):
    """Texto p/ aviso/Resumo/log sem surrogate solto: cada um
    vira o escape literal \\udcXX (nomeia o arquivo quebrado
    sem crashar print/GUI nem gravar caminho quebrado)."""
    texto = str(texto)
    if not _tem_surrogate(texto):
        return texto
    return "".join("\\u%04x" % ord(c)
                   if 0xD800 <= ord(c) <= 0xDFFF else c
                   for c in texto)


def _dia_valido(d, permitir_float):
    if isinstance(d, bool):
        return False
    if permitir_float:
        return (isinstance(d, (int, float))
                and d == d and d not in (float("inf"), float("-inf"))
                and int(d) == d and 0 <= d <= 6)
    return isinstance(d, int) and 0 <= d <= 6


def _dias_validos_varredura(dias, permitir_float):
    """Varredura exata (tipo misto/nao-hashavel): tipo exato
    int/float no caminho rapido, resto pela regra completa."""
    validos = set()
    tipo_pode = {}  # tipo -> pode ser dia (subclasse int/float)
    for d in dias:
        td = type(d)
        if td is int:
            if 0 <= d <= 6:
                validos.add(d)
        elif td is float:
            if permitir_float and d in _DIAS_VALIDOS:
                validos.add(int(d))
        elif td is bool or td is str or d is None:
            continue
        else:
            pode = tipo_pode.get(td)
            if pode is None:
                pode = td is not bool and issubclass(
                    td, (int, float) if permitir_float else int)
                tipo_pode[td] = pode
            if pode and _dia_valido(d, permitir_float):
                validos.add(int(d))
        if len(validos) == 7:
            break
    return sorted(validos)


def _dias_unicos_validos(dias, permitir_float=False):
    """(dias unicos 0-6 ordenados, cortado) sem varrer gigante
    em Python (v3.1.1): 1.000 blocos/eventos x dias com 10.000
    duplicados deduplica em C (set + tipos) e corta p/ no
    maximo 7 dias. cortado = lista com mais de 7 itens (so
    pode ser duplicado/invalido sobrando). Elemento invalido
    e ignorado aqui (quem exige estrutura usa _dias_evento);
    tipo misto/nao-hashavel cai p/ a varredura exata antiga."""
    if not isinstance(dias, list):
        return [], False
    cortado = len(dias) > 7
    try:
        tipos = set(map(type, dias))
        unicos = set(dias)
    except TypeError:
        return _dias_validos_varredura(dias, permitir_float), cortado
    if permitir_float:
        tipos_ok = all(t is not bool
                       and issubclass(t, (int, float))
                       for t in tipos)
    else:
        tipos_ok = all(t is not bool and issubclass(t, int)
                       for t in tipos)
    if not tipos_ok:
        return _dias_validos_varredura(dias, permitir_float), cortado
    return sorted(int(d) for d in unicos & _DIAS_VALIDOS), cortado


def _dias_evento(dias):
    """(dias unicos 0-6 ordenados ou None se invalido, cortado).

    Estrito igual a estrutura/validacao de evento: lista de
    inteiros 0-6 (bool/fracao/texto = invalido; 1.0 vale
    igual ao JS, v3.2.2), deduplicando em C sem copiar a lista
    gigante (v3.1.1). Lista vazia devolve [] (quem exige pelo
    menos um dia confere)."""
    if not isinstance(dias, list):
        return None, False
    cortado = len(dias) > 7
    try:
        tipos = set(map(type, dias))
        unicos = set(dias)
    except TypeError:
        return None, cortado
    if any(t is bool or not issubclass(t, (int, float))
           for t in tipos):
        return None, cortado
    # 1.0 e o mesmo numero JS que 1 (v3.2.2); 1.5 nao.
    if any(isinstance(d, float) and not d.is_integer()
           for d in unicos):
        return None, cortado
    if not {int(d) for d in unicos} <= _DIAS_VALIDOS:
        return None, cortado
    return sorted(int(d) for d in unicos), cortado


def _dias_limpa(dias):
    """Dias p/ gravar: inteiros unicos ordenados em C (v3.1.1),
    preservando inteiro fora de 0-6 como veio (evento inativo
    quebrado nao e mutilado); bool/nao-inteiro fica fora, igual
    a compreensao antiga."""
    if not isinstance(dias, list):
        return []
    try:
        tipos = set(map(type, dias))
        unicos = set(dias)
    except TypeError:
        tipos = None
    if tipos is None or any(
            t is bool or not issubclass(t, (int, float))
            for t in tipos):
        validos = set()
        tipo_pode = {}
        for d in dias:
            td = type(d)
            if td is int:
                validos.add(d)
            elif td is bool or td is str or d is None:
                continue
            else:
                pode = tipo_pode.get(td)
                if pode is None:
                    pode = issubclass(td, (int, float))
                    tipo_pode[td] = pode
                if pode and not (isinstance(d, float)
                                 and not d.is_integer()):
                    validos.add(int(d))
        return sorted(validos)
    return sorted(int(d) for d in unicos)


def _aviso_dias_cortados(quantos, maior, onde):
    return ("%s: dias com mais de 7 itens em %d %s (maior lista "
            "com %d itens): duplicados/invalidos cortados, valem "
            "so os dias unicos de 0 a 6. Enxugue a lista de dias "
            "para no maximo os 7 dias da semana."
            % (onde[0], quantos, onde[1], maior))

PASTAS_MUSICAS = ["madrugada", "manha", "tarde", "noite"]
# Pastas que nunca sao passo de PASTA: nao entram na grade como pool
# (backups nao vai para o GitHub; hora-certa tem passos proprios
# sinal/hora-certa; slides/icons/logo sao imagem; .git e interno).
PASTAS_PROIBIDAS_PASSO = {"backups", ".git", ".github", "icons", "logo",
                          "slides", "hora-certa"}
# Arquivo especifico: idem, exceto hora-certa (sinal.mp3/hora-07.mp3
# como arquivo especifico toca de verdade, esta na grade).
TOPOS_PROIBIDOS_ARQUIVO = {"backups", ".git", ".github", "icons", "logo",
                          "slides"}
EXT_SLIDES = {".png", ".jpg", ".jpeg", ".webp", ".gif"}
EXT_AUDIO_IGNORADO = {".wav", ".ogg", ".m4a", ".aac", ".flac", ".wma", ".opus"}
# Subpasta com estes nomes NUNCA entra na grade, em qualquer nivel
# (ex.: musicas/.git/, musicas/backups/): nao sobe para o GitHub como
# audio da radio. Nomes genericos (logo/, slides/) aninhados sao
# pastas comuns do usuario e continuam valendo.
PASTAS_PROIBIDAS_ANINHADAS = {".git", ".github", "backups"}
LIMITE_SITE = 1_000_000_000          # 1 GB do GitHub Pages (aprox.)
LIMITE_BANDA_MES = 100_000_000_000   # 100 GB/mes, limite suave do Pages
LIMITE_ARQUIVO_GITHUB = 100_000_000  # 100 MB: GitHub recusa o arquivo


class OperacaoCancelada(Exception):
    """Usuario cancelou gerar/resumo/salvar; nada foi gravado pela metade."""


def _eh_link(caminho):
    """Atalho/link simbolico OU junction do Windows?

    Link nao sobe para o GitHub como conteudo: arquivo/pasta linkada
    fica FORA da grade, com aviso nomeando (copie de verdade para
    dentro do projeto). No Windows, junction nao e islink nas versoes
    antigas do Python: detecta pelo reparse point, conferindo a tag
    (symlink/junction) via ctypes quando possivel - arquivo de nuvem
    (OneDrive) tambem e reparse, mas com outra tag e NAO e link.
    Qualquer duvida/erro na conferencia: trata como link (seguro).
    """
    try:
        if os.path.islink(caminho):
            return True
        isjunction = getattr(os.path, "isjunction", None)
        if isjunction is not None and isjunction(caminho):
            return True
        atributos = getattr(os.lstat(caminho), "st_file_attributes", 0)
        if not atributos & 0x400:  # FILE_ATTRIBUTE_REPARSE_POINT
            return False
    except OSError:
        return False
    if not sys.platform.startswith("win"):
        return True
    try:  # tag do reparse point: so symlink/junction contam como link
        import ctypes
        from ctypes import wintypes
        kernel32 = ctypes.windll.kernel32
        kernel32.CreateFileW.restype = wintypes.HANDLE
        handle = kernel32.CreateFileW(
            str(caminho), 0, 0x00000007, None, 3,  # OPEN_EXISTING
            0x00200000 | 0x02000000, None)  # OPEN_REPARSE_POINT|BACKUP_SEMANTICS
        if handle in (None, -1, wintypes.HANDLE(-1).value):
            return True
        try:
            buffer = ctypes.create_string_buffer(1024)
            retornados = wintypes.DWORD(0)
            ok = kernel32.DeviceIoControl(
                handle, 0x000900A8, None, 0,  # FSCTL_GET_REPARSE_POINT
                buffer, len(buffer), ctypes.byref(retornados), None)
            if not ok or retornados.value < 4:
                return True
            tag = int.from_bytes(buffer.raw[:4], "little")
            # IO_REPARSE_TAG_SYMLINK / IO_REPARSE_TAG_MOUNT_POINT
            return tag in (0xA000000C, 0xA0000003)
        finally:
            kernel32.CloseHandle(handle)
    except Exception:
        return True


_NOMES_GIT_CAIXA = (".git", ".GIT", ".Git", ".gIt", ".giT",
                    ".GIt", ".GiT", ".gIT")


def _head_git_valido(gitdir):
    """HEAD de gitdir valido: ref: refs/... ou SHA solto (40/64)."""
    try:
        cabeca = _ler_texto_teto(Path(gitdir) / "HEAD", 4096).strip()
    except OSError:
        return False
    if re.fullmatch(r"[0-9a-fA-F]{40}|[0-9a-fA-F]{64}", cabeca):
        return True
    if not cabeca.startswith("ref:"):
        return False
    ref = cabeca[4:].strip()
    return (ref.startswith("refs/") and ".." not in ref
            and not any(c.isspace() or ord(c) < 32 for c in ref)
            and not ref.endswith(("/", ".lock")))


def _gitdir_valido(gitdir):
    """Pasta e um gitdir de verdade (igual ao Git, conferido com
    git real v3.1.3): HEAD valido + objects/ + refs/ (ou
    commondir apontando p/ onde objects/refs moram, worktree/
    submodulo). So config/HEAD, HEAD lixo ou sem objects/refs o
    Git NAO reconhece como repositorio: o conteudo da pasta
    SOBE no git add -A como arquivo comum."""
    gitdir = Path(gitdir)
    if not gitdir.is_dir() or not _head_git_valido(gitdir):
        return False
    comum = gitdir
    arquivo_comum = gitdir / "commondir"
    if arquivo_comum.is_file():
        try:
            destino = _ler_texto_teto(arquivo_comum, 4096).strip()
        except OSError:
            return False
        if destino:
            comum = (gitdir / destino).resolve() \
                if not os.path.isabs(destino) else Path(destino)
    return (comum / "objects").is_dir() and (comum / "refs").is_dir()


def _git_exato_valido(pasta):
    """O .git EXATO (minusculo) de pasta e repo valido?

    Pasta .git valida, arquivo gitdir: apontando p/ gitdir
    valido e symlink p/ gitdir valido contam (git real: viram
    gitlink/travam sem commit). Gitdir quebrado, .git symlink
    p/ pasta comum/quebrado e .git so com config/HEAD NAO sao
    repo: conteudo sobe no git add -A (v3.1.3)."""
    entrada = Path(pasta) / ".git"
    if not os.path.lexists(entrada):
        return False
    if entrada.is_dir():
        return _gitdir_valido(entrada)
    if entrada.is_file():
        # Arquivo gitdir: (worktree/submodulo) ou symlink p/ ele.
        try:
            texto = _ler_texto_teto(entrada, 4096).strip()
        except OSError:
            return False
        if not texto.startswith("gitdir:"):
            return False
        destino = texto[len("gitdir:"):].strip()
        if not destino:
            return False
        alvo = (Path(pasta) / destino) \
            if not os.path.isabs(destino) else Path(destino)
        return _gitdir_valido(alvo)
    return False


def _tem_git_dentro(caminho):
    """Pasta e raiz de repo VALIDO (.git exato valido, v3.1.3).

    Antes qualquer .git/.GIT contava: .git quebrado/falso
    escondia conteudo que SOBE de verdade no git add -A (fora
    da grade/tamanho, aviso afirmando o contrario). Agora so
    repo valido fica fora; .git invalido e .GIT outra caixa
    sao avisados nomeando por _avisos_links_e_proibidas e o
    conteudo entra na grade/tamanho igual ao staged real."""
    caminho = Path(caminho)
    # lexists barato primeiro: sem .git exato nao le HEAD nenhum
    # (hora-certa/ tem centenas de arquivos e isto roda por pasta).
    if not os.path.lexists(caminho / ".git"):
        return False
    return _git_exato_valido(caminho)


def _gits_invalidos_em(pasta):
    """[(nome, tem_conteudo)] de .git invalido/.GIT em pasta.

    .git exato invalido (quebrado/falso) e variantes de caixa
    (.GIT/.Git: o Git so le .git exato; variante com arquivo
    dentro TRAVA o git add -A inteiro com invalid path, vazia
    nao sobe nem trava no Linux mas colide no Windows).
    tem_conteudo = arquivo/link ou pasta com algum arquivo."""
    pasta = Path(pasta)
    achados = []
    for nome in _NOMES_GIT_CAIXA:
        entrada = pasta / nome
        if not os.path.lexists(entrada):
            continue
        if nome == ".git" and _git_exato_valido(pasta):
            continue
        if entrada.is_dir() and not _eh_link(entrada):
            tem = any(True for _r, _d, arqs in os.walk(entrada)
                      if arqs)
        else:
            tem = True
        achados.append((nome, tem))
    return achados


def _repo_embutido_de(base, rel):
    """Rel da pasta-raiz de repo embutido VALIDO que contem rel.

    Pasta copiada com repo valido dentro (ex.:
    musicas/copiada/.git): o Git nao sobe o conteudo dela como
    arquivo (vira gitlink/404), entao nada dela entra na
    grade/tamanho. .git invalido/.GIT nao e embutido: conteudo
    sobe e cataloga (aviso nomeia o .git quebrado). A raiz do
    projeto com .git valido e o repositorio normal da radio."""
    base = Path(base)
    partes = [x for x in str(rel).split("/") if x]
    atual = base
    for i, parte in enumerate(partes):
        atual = atual / parte
        if _tem_git_dentro(atual):
            return "/".join(partes[:i + 1])
    return None


def _repos_embutidos(base):
    """Raizes de repo embutido VALIDO (rel posix, ordenadas),
    sem descer no interior delas nem em link/.git do topo."""
    base = Path(base)
    achados = []
    for raiz, dirs, _arquivos in os.walk(base):
        rel_raiz = Path(raiz).relative_to(base)
        novos = []
        for nome in sorted(dirs):
            caminho = Path(raiz) / nome
            if _eh_link(caminho) or nome.lower() == ".git":
                continue
            if not rel_raiz.parts and nome.lower() == "backups":
                continue
            if _tem_git_dentro(caminho):
                achados.append((rel_raiz / nome).as_posix())
                continue  # interior inteiro fora, um aviso so
            novos.append(nome)
        dirs[:] = novos
    return achados


def _motivo_fora_da_grade(base, rel, eh_pasta=False):
    """Motivo de rel ficar fora da grade (link/proibida), ou None.

    Vale para arquivo (eh_pasta=False) e pasta: qualquer componente
    atalho/link (symlink/junction, para dentro ou para fora - no
    GitHub o conteudo nao sobe), repo embutido VALIDO, pasta
    proibida no topo (backups/.git/icons/logo; hora-certa/ e
    slides/ valem no topo) ou subpasta proibida aninhada
    (.git/.GIT/backups em qualquer nivel - o interior do .git
    nunca e audio, mesmo quebrado). Conteudo de pasta com .git
    invalido NAO tem motivo: sobe e entra na grade (v3.1.3)."""
    partes = [p for p in str(rel).split("/") if p]
    atual = Path(base)
    for parte in partes:
        atual = atual / parte
        if _eh_link(atual):
            return ("atalho/link (symlink/junction) nao sobe para o "
                    "GitHub; copie de verdade para dentro do projeto")
    embutido = _repo_embutido_de(base, rel)
    if embutido:
        return ("repo embutido em %s/ (pasta copiada com .git "
                "valido dentro nao sobe como arquivo; apague o .git "
                "de dentro de %s para o conteudo entrar na grade)"
                % (embutido, embutido))
    pastas = partes if eh_pasta else partes[:-1]
    for i, parte in enumerate(pastas):
        if i > 0 and parte.lower() in PASTAS_PROIBIDAS_ANINHADAS:
            return ("subpasta proibida %s/ aninhada nao entra na grade"
                    % parte)
        if i == 0 and parte.lower() in PASTAS_PROIBIDAS_PASSO \
                and parte.lower() not in ("hora-certa", "slides"):
            return "pasta %s/ nao entra na grade" % parte
    return None


def _eh_leia_me_nao_audio(nome):
    """LEIA-ME.txt e afins ficam fora; LEIA-ME-*.mp3 e audio e TOCA."""
    return (nome.upper().startswith("LEIA-ME")
            and Path(nome).suffix.lower() != ".mp3")

# ---------------------------------------------------------------- MP3 parser
_BITRATE = {
    # (versao, layer) -> kbps por indice 1..14
    ("1", 1): [32, 64, 96, 128, 160, 192, 224, 256, 288, 320, 352, 384, 416, 448],
    ("1", 2): [32, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320, 384],
    ("1", 3): [32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320],
    ("2", 1): [32, 48, 56, 64, 80, 96, 112, 128, 144, 160, 176, 192, 224, 256],
    ("2", 2): [8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160],
    ("2", 3): [8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160],
}
_SAMPLE_RATE = {"1": [44100, 48000, 32000], "2": [22050, 24000, 16000],
                "2.5": [11025, 12000, 8000]}

# Busca do proximo sync em C (regex sobre mmap): arquivo segmentado
# patologico (trechos validos + megabytes de 0xFF/lixo) nao varre
# byte a byte em Python. Classes = cabecalhos MPEG possiveis.
def _classe_bytes(valores):
    return b"[" + b"".join(re.escape(bytes([v])) for v in valores) + b"]"


_RE_SYNC = re.compile(
    rb"\xff"
    + _classe_bytes([b for b in range(0xE0, 0x100)
                     if ((b >> 3) & 0x03) != 1 and ((b >> 1) & 0x03) != 0])
    + _classe_bytes([b for b in range(256)
                     if (b >> 4) not in (0, 15) and ((b >> 2) & 0x03) != 3]))
_cache_cabecalho = {}
# Tetos declarados da ressincronizacao apos lixo (v1.6): por trecho
# (1 MB sem frame confirmado) E no arquivo inteiro - total de
# candidatos a sync examinados. Segmentado candidato-denso (trechos
# validos alternando com centenas de KB de cabecalhos falsos a cada
# poucos bytes) escapava do teto por trecho e levava ~0,3 s/MB sem
# limite (200 MB = ~1 min). Com o teto global, para em fracao de
# segundo, AVISA nomeando a posicao e a duracao vale so dos frames
# ja contados - nunca congela nem entra errada em silencio.
TETO_LIXO_TRECHO = 1_000_000
TETO_CANDIDATOS_RESYNC = 400_000


def _cabecalho_frame(dados, pos):
    """Valida um cabecalho MPEG em pos; devolve dict ou None."""
    if pos + 4 > len(dados):
        return None
    b0, b1, b2 = dados[pos], dados[pos + 1], dados[pos + 2]
    if b0 != 0xFF or (b1 & 0xE0) != 0xE0:
        return None
    chave_cache = (b1 << 8) | b2
    if chave_cache in _cache_cabecalho:
        return _cache_cabecalho[chave_cache]
    versao_bits = (b1 >> 3) & 0x03
    layer_bits = (b1 >> 1) & 0x03
    if versao_bits == 1 or layer_bits == 0:
        _cache_cabecalho[chave_cache] = None
        return None
    versao = {3: "1", 2: "2", 0: "2.5"}[versao_bits]
    layer = {3: 1, 2: 2, 1: 3}[layer_bits]
    br_idx = (b2 >> 4) & 0x0F
    sr_idx = (b2 >> 2) & 0x03
    padding = (b2 >> 1) & 0x01
    if br_idx == 0 or br_idx == 15 or sr_idx == 3:
        _cache_cabecalho[chave_cache] = None
        return None
    tabela = _BITRATE[("1" if versao == "1" else "2", layer)]
    bitrate = tabela[br_idx - 1] * 1000
    sample_rate = _SAMPLE_RATE[versao][sr_idx]
    if layer == 1:
        tamanho = (12 * bitrate // sample_rate + padding) * 4
        amostras = 384
    elif layer == 2:
        tamanho = 144 * bitrate // sample_rate + padding
        amostras = 1152
    else:
        coef = 144 if versao == "1" else 72
        tamanho = coef * bitrate // sample_rate + padding
        amostras = 1152 if versao == "1" else 576
    if tamanho < 4:
        _cache_cabecalho[chave_cache] = None
        return None
    cab = {"tamanho": tamanho, "amostras": amostras,
           "sample_rate": sample_rate, "bitrate": bitrate}
    _cache_cabecalho[chave_cache] = cab
    return cab


def analisar_mp3_propria(caminho, cancelar=None, progresso_arquivo=None):
    """Analisa os frames MPEG somando a duracao real e AVISANDO problemas.

    Devolve dict: duracao (segundos ou None), frames, bytes_ignorados,
    avisos (lista de textos, sem o nome do arquivo).
    Lixo antes/entre frames: ressincroniza no proximo frame confirmado
    (cabecalho valido seguido de outro valido ou do fim exato) e conta os
    bytes ignorados - a duracao nao para no lixo nem entra errada em
    silencio. Frame final truncado e cauda apos o audio tambem avisam.
    Tag ID3v1 (128 bytes no fim) e reconhecida e nao vira aviso.
    Arquivo segmentado patologico (trechos validos + lixo repetido,
    inclusive megabytes de 0xFF) nao congela: leitura por mmap (sem
    trazer o arquivo gigante inteiro para a memoria), busca do sync
    em C com teto de 1 MB por trecho E teto global de candidatos
    examinados no arquivo inteiro (candidato-denso segmentado para
    rapido, com aviso), avisos de lixo agregados (os 10 primeiros
    nomeados + resumo com total), progresso_arquivo(pos, total)
    chamado durante a leitura (a janela mostra % do arquivo, nao so
    do passo) e cancelar() conferido dentro do arquivo - Cancelar
    responde sem esperar o fim.
    """
    resultado = {"duracao": None, "frames": 0, "bytes_ignorados": 0,
                 "avisos": []}
    try:
        arquivo = open(caminho, "rb")
    except OSError as erro:
        resultado["avisos"].append("nao deu para ler o arquivo: %s" % erro)
        return resultado
    with arquivo:
        try:
            tamanho_arquivo = os.fstat(arquivo.fileno()).st_size
        except OSError as erro:
            resultado["avisos"].append(
                "nao deu para ler o arquivo: %s" % erro)
            return resultado
        if tamanho_arquivo == 0:
            return resultado
        try:
            dados = mmap.mmap(arquivo.fileno(), 0,
                              access=mmap.ACCESS_READ)
        except (OSError, ValueError):
            # Sem mmap (exotico): le em fluxo so o necessario nao da;
            # cai para leitura comum, ainda com teto/cancelar abaixo.
            arquivo.seek(0)
            dados = arquivo.read()
        try:
            return _analisar_mp3_dados(dados, resultado, cancelar,
                                       progresso_arquivo)
        finally:
            fechar = getattr(dados, "close", None)
            if fechar is not None:
                fechar()


def _analisar_mp3_dados(dados, resultado, cancelar,
                        progresso_arquivo=None):
    limite = len(dados)
    if limite >= 128 and dados[limite - 128:limite - 125] == b"TAG":
        limite -= 128  # ID3v1: tag conhecida, nao e lixo
    pos = 0
    if dados[:3] == b"ID3" and len(dados) >= 10:  # pula a tag ID3v2
        tamanho_tag = ((dados[6] & 0x7F) << 21 | (dados[7] & 0x7F) << 14
                       | (dados[8] & 0x7F) << 7 | (dados[9] & 0x7F))
        pos = 10 + tamanho_tag + (10 if dados[5] & 0x10 else 0)
        if pos > limite:
            resultado["avisos"].append(
                "tag ID3 maior que o arquivo (arquivo truncado?)")
            return resultado

    def confirmado(p):
        """Frame em p confirmado pelo frame seguinte ou pelo fim exato."""
        cab = _cabecalho_frame(dados, p)
        if cab is None:
            return None
        proximo = p + cab["tamanho"]
        if proximo == limite:
            return cab
        if proximo > limite:
            return None
        return cab if _cabecalho_frame(dados, proximo) is not None else None

    def conferir_cancelar():
        if cancelar is not None and cancelar():
            raise OperacaoCancelada(
                "Leitura do MP3 cancelada pelo usuario; nada foi "
                "gravado.")

    # Progresso limitado (v1.7): so avisa quando o % INTEIRO muda E
    # passaram >=0,1 s do ultimo aviso (primeiro e 100% sempre).
    # Segmentado com milhares de trechos chamava o callback milhares
    # de vezes (flood de janela.after na GUI) para mostrar o mesmo %.
    _prog_estado = {"pct": -1, "quando": 0.0}

    def avisar_progresso(posicao):
        if progresso_arquivo is None or limite <= 0:
            return
        posicao = min(max(posicao, 0), limite)
        pct = int(posicao * 100 / limite)
        agora = time.monotonic()
        if pct == _prog_estado["pct"]:
            return
        if (_prog_estado["pct"] >= 0 and pct < 100
                and agora - _prog_estado["quando"] < 0.1):
            return  # % novo cedo demais: o proximo aviso alcanca
        _prog_estado["pct"] = pct
        _prog_estado["quando"] = agora
        try:
            progresso_arquivo(posicao, limite)
        except Exception:
            pass  # progresso nunca derruba a leitura

    frames = 0
    duracao = 0.0
    formato = None
    formato_mudou = False
    esperando_frame = True  # posicao exata onde um frame deveria comecar
    trechos_lixo = 0
    lixo_resumido = 0  # bytes de lixo alem dos 10 avisos nomeados
    candidatos = 0     # candidatos a sync examinados (teto global)
    avisar_progresso(pos)
    while pos + 4 <= limite:
        if frames and (frames & 8191) == 0:
            conferir_cancelar()
            avisar_progresso(pos)
        cab = _cabecalho_frame(dados, pos)
        if cab is not None and not esperando_frame:
            cab = confirmado(pos)  # varrendo lixo: exige confirmacao
        if cab is None:
            # Lixo/truncamento: procura o proximo frame confirmado.
            # Busca em C (regex de sync sobre mmap), limitada ao teto
            # declarado de 1 MB por trecho: mais que isso sem frame
            # confirmado para a busca e AVISA, em vez de varrer um
            # arquivo gigante de 0xFF por minutos.
            conferir_cancelar()
            avisar_progresso(pos)
            inicio_lixo = pos
            achou = None
            procura = pos + 1
            fim_busca = min(limite,
                            inicio_lixo + TETO_LIXO_TRECHO + 4)
            teto_candidatos = False
            while procura + 4 <= fim_busca:
                m = _RE_SYNC.search(dados, procura, fim_busca)
                if m is None:
                    break
                procura = m.start()
                if procura - inicio_lixo > TETO_LIXO_TRECHO:
                    break
                candidatos += 1
                if candidatos > TETO_CANDIDATOS_RESYNC:
                    teto_candidatos = True
                    break
                if confirmado(procura) is not None:
                    achou = procura
                    break
                procura += 1
                if (candidatos & 0x7FFF) == 0:
                    conferir_cancelar()
                    avisar_progresso(procura)
            if achou is None and teto_candidatos:
                # Teto GLOBAL (v1.6): segmentado candidato-denso nao
                # escapa somando trechos abaixo do teto por trecho.
                resultado["bytes_ignorados"] += limite - inicio_lixo
                resultado["avisos"].append(
                    "arquivo segmentado/candidato-denso: teto de %d "
                    "candidatos de ressincronizacao atingido na "
                    "posicao %d; o resto do arquivo nao foi varrido "
                    "e a duracao vale so dos %d frame(s) ja contados; "
                    "confira/converta o MP3"
                    % (TETO_CANDIDATOS_RESYNC, inicio_lixo, frames))
                pos = limite
                break
            teto_lixo = (
                achou is None
                and limite - inicio_lixo > TETO_LIXO_TRECHO
                and dados.find(b"\xff",
                               inicio_lixo + TETO_LIXO_TRECHO + 1,
                               limite) >= 0)
            if achou is None and teto_lixo:
                resultado["bytes_ignorados"] += limite - inicio_lixo
                resultado["avisos"].append(
                    "mais de 1 MB sem frame MPEG valido a partir da "
                    "posicao %d: busca interrompida (teto declarado) "
                    "e o resto do arquivo nao foi varrido; confira/"
                    "converta o MP3" % inicio_lixo)
                pos = limite
                break
            if achou is None:
                resto = limite - inicio_lixo
                if frames and resto:
                    # Pode ser frame final truncado ou cauda apos o audio.
                    resultado["bytes_ignorados"] += resto
                    resultado["avisos"].append(
                        "%d byte(s) apos o ultimo frame valido ignorados "
                        "(cauda/tag desconhecida ou frame truncado)" % resto)
                elif resto:
                    resultado["bytes_ignorados"] += resto
                pos = limite
                break
            ignorados = achou - inicio_lixo
            resultado["bytes_ignorados"] += ignorados
            trechos_lixo += 1
            if trechos_lixo <= 10:
                onde = ("antes do primeiro frame" if frames == 0
                        else "entre frames")
                resultado["avisos"].append(
                    "%d byte(s) de lixo %s ignorados (posicao %d); "
                    "duracao contada so dos frames validos"
                    % (ignorados, onde, inicio_lixo))
            else:
                lixo_resumido += ignorados
            pos = achou
            esperando_frame = True
            continue
        proximo = pos + cab["tamanho"]
        if proximo > limite:
            resultado["bytes_ignorados"] += limite - pos
            resultado["avisos"].append(
                "frame final truncado: faltam %d byte(s); "
                "duracao contada ate o frame anterior" % (proximo - limite))
            pos = limite
            break
        atual = (cab["sample_rate"],)
        if formato is None:
            formato = atual
        elif atual != formato and not formato_mudou:
            formato_mudou = True
            resultado["avisos"].append(
                "sample rate muda no meio do arquivo (%d -> %d Hz); "
                "confira se o MP3 esta integro" % (formato[0], atual[0]))
        frames += 1
        duracao += cab["amostras"] / cab["sample_rate"]
        pos = proximo
        esperando_frame = True
    if frames and pos < limite:
        resto = limite - pos
        if resto:
            resultado["bytes_ignorados"] += resto
            resultado["avisos"].append(
                "%d byte(s) apos o ultimo frame valido ignorados" % resto)
    if trechos_lixo > 10:
        resultado["avisos"].append(
            "mais %d trecho(s) de lixo entre frames ignorados "
            "(%d byte(s) no total alem dos 10 primeiros nomeados "
            "acima); duracao contada so dos frames validos - "
            "arquivo segmentado/danificado, confira/converta o MP3"
            % (trechos_lixo - 10, lixo_resumido))
    resultado["frames"] = frames
    if frames and duracao > 0:
        resultado["duracao"] = duracao
    avisar_progresso(limite)
    return resultado


def duracao_mp3_propria(caminho):
    """Duracao em segundos somando os frames MPEG; None se nao der."""
    return analisar_mp3_propria(caminho)["duracao"]


def duracao_ffprobe(caminho, cancelar=None):
    exe = shutil.which("ffprobe")
    if not exe:
        return None
    processo = None
    try:
        processo = subprocess.Popen(
            [exe, "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", str(caminho)],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
        limite_tempo = time.monotonic() + 30
        while True:
            try:
                saida, _ = processo.communicate(timeout=0.05)
                break
            except subprocess.TimeoutExpired:
                if cancelar is not None and cancelar():
                    processo.kill()
                    processo.communicate()
                    raise OperacaoCancelada(
                        "Conferencia do MP3 cancelada pelo usuario; "
                        "nada foi gravado.")
                if time.monotonic() > limite_tempo:
                    processo.kill()
                    processo.communicate()
                    return None
        valor = float(saida.strip())
        return valor if valor > 0 else None
    except OperacaoCancelada:
        raise
    except (OSError, ValueError, subprocess.SubprocessError):
        return None


# Cache de duracao/validacao por arquivo (caminho + tamanho + mtime):
# o mesmo MP3 em 120 passos/pastas e lido UMA vez; mudou o arquivo
# (tamanho ou data), le de novo. Sem cache, salvar relia tudo a cada
# passo e congelava a janela.
_cache_duracao = {}
_cache_duracao_trava = threading.Lock()


def duracao_mp3(caminho, cancelar=None, progresso_arquivo=None):
    """Duracao com conferencia e avisos (com cache por arquivo)."""
    try:
        info = os.stat(caminho)
        chave = (os.path.abspath(str(caminho)), info.st_size,
                 info.st_mtime_ns)
    except OSError:
        chave = None
    if chave is not None:
        with _cache_duracao_trava:
            guardado = _cache_duracao.get(chave)
        if guardado is not None:
            copia = dict(guardado)
            copia["avisos"] = list(guardado["avisos"])
            return copia
    resultado = _duracao_mp3_sem_cache(caminho, cancelar=cancelar,
                                       progresso_arquivo=progresso_arquivo)
    if chave is not None:
        with _cache_duracao_trava:
            if len(_cache_duracao) > 5000:
                _cache_duracao.clear()
            guardado = dict(resultado)
            guardado["avisos"] = list(resultado["avisos"])
            _cache_duracao[chave] = guardado
    return resultado


def _duracao_mp3_sem_cache(caminho, cancelar=None,
                           progresso_arquivo=None):
    """Duracao com conferencia e avisos. Devolve dict:
    duracao (s ou None), metodo ("proprio"/"ffprobe"/"falhou"),
    avisos (sem nome do arquivo), conferido_ffprobe, divergente.

    Parser proprio primeiro. Se o ffprobe existir no PC, confere TODOS os
    arquivos: divergencia acima de max(1s, 2%) vira aviso nomeando as duas
    duracoes e vale a do parser (frames reais; o ffprobe estima pelo
    tamanho do arquivo e lixo/tag infla a estimativa dele). Se o parser
    nao achar frames e o ffprobe ler, entra pela duracao do ffprobe, com
    aviso. Nada entra silencioso com duracao errada.
    """
    analise = analisar_mp3_propria(caminho, cancelar=cancelar,
                                   progresso_arquivo=progresso_arquivo)
    avisos = list(analise["avisos"])
    tem_ffprobe = shutil.which("ffprobe") is not None
    dur_ffprobe = (duracao_ffprobe(caminho, cancelar=cancelar)
                   if tem_ffprobe else None)
    if analise["duracao"]:
        divergente = False
        if tem_ffprobe and dur_ffprobe is None:
            avisos.append("ffprobe nao conseguiu ler este arquivo; "
                          "duracao pelo parser proprio, confira o MP3")
        elif dur_ffprobe:
            diferenca = abs(dur_ffprobe - analise["duracao"])
            if diferenca > max(1.0, 0.02 * analise["duracao"]):
                divergente = True
                avisos.append(
                    "duracao diverge: parser proprio %.2fs x ffprobe %.2fs; "
                    "usada a do parser (frames reais). Confira o arquivo "
                    "(lixo/tag ou MP3 danificado infla o ffprobe)"
                    % (analise["duracao"], dur_ffprobe))
        return {"duracao": analise["duracao"], "metodo": "proprio",
                "avisos": avisos, "conferido_ffprobe": tem_ffprobe,
                "divergente": divergente}
    if dur_ffprobe:
        avisos.append("parser proprio nao achou frames validos; "
                      "duracao lida pelo ffprobe, confira o arquivo")
        return {"duracao": dur_ffprobe, "metodo": "ffprobe",
                "avisos": avisos, "conferido_ffprobe": True,
                "divergente": False}
    return {"duracao": None, "metodo": "falhou", "avisos": avisos,
            "conferido_ffprobe": tem_ffprobe, "divergente": False}


# ------------------------------------------------------------------- varredura
def titulo_de(nome_arquivo):
    base = Path(nome_arquivo).stem
    titulo = re.sub(r"[_-]+", " ", base)
    titulo = re.sub(r"\s+", " ", titulo).strip()
    return titulo[:1].upper() + titulo[1:] if titulo else base


def _arquivos(pasta, base=None):
    """Arquivos reais sob pasta (sem seguir link nem entrar em
    subpasta proibida aninhada .git/backups; link fica fora).

    Com base, pasta-mae atalho/link tambem fica fora: musicas/
    inteira linkada para fora nao entra na grade por musicas/manha/
    (nem vinhetas/, comerciais/, hora-certa/, slides/ linkadas) -
    o aviso de _avisos_links_e_proibidas nomeia a pasta-mae e a
    grade concorda com ele, sem conteudo de fora morrendo no GitHub.
    """
    pasta = Path(pasta)
    if base is not None:
        try:
            rel = pasta.relative_to(Path(base))
        except ValueError:
            rel = None
        if rel is not None:
            atual = Path(base)
            for parte in rel.parts:
                atual = atual / parte
                if _eh_link(atual):
                    return []
    if not pasta.is_dir() or _eh_link(pasta):
        return []
    if base is not None:
        try:
            rel_pasta = pasta.relative_to(Path(base)).as_posix()
        except ValueError:
            rel_pasta = ""
        if rel_pasta and _repo_embutido_de(base, rel_pasta):
            return []  # repo embutido: conteudo nao sobe (aviso nomeia)
    saida = []
    for raiz, dirs, arquivos in os.walk(pasta):
        # Nome com bytes invalidos (surrogate, v3.1.1) fica fora
        # da grade em qualquer nivel: nao grava caminho quebrado
        # no grade.js; _nomes_invalidos avisa nomeando (agregado).
        # Repo embutido (subpasta com .git dentro, v3.1.2) idem:
        # nao desce nem cataloga, _avisos_links_e_proibidas nomeia.
        dirs[:] = sorted(
            d for d in dirs
            if d.lower() not in PASTAS_PROIBIDAS_ANINHADAS
            and not _tem_surrogate(d)
            and not _eh_link(Path(raiz) / d)
            and not _tem_git_dentro(Path(raiz) / d))
        for nome in arquivos:
            if _tem_surrogate(nome):
                continue
            caminho = Path(raiz) / nome
            if caminho.is_file() and not _eh_link(caminho):
                saida.append(caminho)
    return sorted(saida, key=lambda p: str(p).lower())


def _pastas_com_mp3(base):
    """Pastas (relativas) com MP3 real nela ou nas subpastas.

    Fora: link (arquivo ou pasta), subpasta proibida aninhada e os
    topos que nao sao audio da programacao. LEIA-ME-*.mp3 conta
    (e audio e toca). Inclui as pastas-mae (musicas/ contem
    musicas/manha/), como os pools recursivos da grade.
    """
    base = Path(base)
    pastas = set()
    for raiz, dirs, arquivos in os.walk(base):
        rel_raiz = Path(raiz).relative_to(base)
        topo = rel_raiz.parts[0].lower() if rel_raiz.parts else ""
        dirs[:] = sorted(
            d for d in dirs
            if not _eh_link(Path(raiz) / d)
            and not _tem_surrogate(d)
            and not _tem_git_dentro(Path(raiz) / d)
            and not (rel_raiz.parts
                     and d.lower() in PASTAS_PROIBIDAS_ANINHADAS)
            and not (not rel_raiz.parts
                     and d.lower() in PASTAS_PROIBIDAS_PASSO))
        if topo in PASTAS_PROIBIDAS_PASSO:
            continue
        for nome in arquivos:
            if _tem_surrogate(nome):
                continue
            if Path(nome).suffix.lower() != ".mp3":
                continue
            if _eh_link(Path(raiz) / nome):
                continue
            partes = rel_raiz.parts
            for i in range(1, len(partes) + 1):
                pastas.add("/".join(partes[:i]))
    return pastas


def _nomes_invalidos(base):
    """(total, exemplos seguros ate o teto) de nome com bytes
    que nao sao UTF-8 valido (surrogateescape, v3.1.1), em
    qualquer pasta/nivel do projeto - MP3, slide/imagem ou
    outro arquivo, e pasta inteira (conta a pasta uma vez, sem
    descer nela). So o interior de .git/ fica fora (interno do
    Git). Esses nomes ficam FORA da grade (nunca grava caminho
    quebrado no grade.js nem derruba gerar/Resumo com
    UnicodeEncodeError); o aviso agregado nomeia os exemplos
    com escape \\udcXX e manda renomear."""
    base = Path(base)
    total = 0
    exemplos = []
    for raiz, dirs, arquivos in os.walk(base):
        rel_raiz = Path(raiz).relative_to(base)
        novos_dirs = []
        for nome in sorted(dirs):
            if nome.lower() == ".git":
                continue
            if _tem_surrogate(nome):
                total += 1
                if len(exemplos) < EXEMPLOS_RESUMO_MAX:
                    exemplos.append(
                        _nome_seguro((rel_raiz / nome).as_posix())
                        + "/")
                continue  # nao desce: a pasta inteira fica fora
            if _eh_link(Path(raiz) / nome):
                continue  # link nao desce (aviso proprio nomeia)
            if _tem_git_dentro(Path(raiz) / nome):
                continue  # repo embutido: aviso proprio nomeia
            novos_dirs.append(nome)
        dirs[:] = novos_dirs
        for nome in sorted(arquivos):
            if _tem_surrogate(nome):
                total += 1
                if len(exemplos) < EXEMPLOS_RESUMO_MAX:
                    exemplos.append(
                        _nome_seguro((rel_raiz / nome).as_posix()))
    return total, exemplos


def _aviso_git_invalido(rel_pasta, nome, tem_conteudo, raiz=False):
    """Texto verdadeiro p/ .git invalido/.GIT (v3.1.3, git real)."""
    onde = "na raiz do projeto" if raiz else "em %s/" % _nome_seguro(
        rel_pasta)
    if nome != ".git":
        if tem_conteudo:
            return (
                "%s %s com caixa errada (o Git so le .git exato, "
                "minusculo): com arquivo dentro ele TRAVA o git "
                "add -A inteiro (invalid path, nada sobe) ate "
                "apagar/renomear. Apague o %s %s (ou renomeie "
                "para .git se for o repositorio de verdade) e "
                "confira com git status; o conteudo da pasta "
                "esta catalogado/contado como o que sobe depois "
                "da correcao." % (nome, onde, nome, onde))
        return (
            "%s vazio %s com caixa errada (o Git so le .git "
            "exato): vazio nao sobe nem trava no Linux/GitHub, "
            "mas confunde e colide no Windows. Apague o %s %s; "
            "o conteudo da pasta sobe e esta na grade/tamanho."
            % (nome, onde, nome, onde))
    if raiz:
        return (
            ".git da raiz INVALIDO/quebrado (gitdir apontando "
            "para nada, symlink para pasta comum ou .git so com "
            "config/HEAD sem objects/refs): a raiz NAO e "
            "repositorio e git add/status nela FALHA ate "
            "corrigir. Apague/corrija esse .git da raiz e rode "
            "git init de novo (ou restaure o .git de verdade); "
            "o conteudo esta catalogado/contado como o que "
            "sobe depois da correcao - nao envie achando que "
            "ja e repositorio.")
    return (
        ".git INVALIDO/quebrado em %s/ (gitdir apontando para "
        "nada, symlink para pasta comum ou .git so com "
        "config/HEAD sem objects/refs): NAO e repositorio, o "
        "conteudo de %s/ SOBE no git add -A como arquivo "
        "comum e esta na grade/tamanho (o .git quebrado em si "
        "nao sobe). Apague o .git de dentro de %s para nao "
        "confundir (se era repositorio de verdade, restaure o "
        ".git completo) e confira com git status."
        % (_nome_seguro(rel_pasta), _nome_seguro(rel_pasta),
           _nome_seguro(rel_pasta)))


def _avisos_links_e_proibidas(base):
    """Avisos nomeando link/subpasta proibida/.git invalido.

    Varre o projeto inteiro (menos o interior de backups/.git
    do topo): link e subpasta .git/backups aninhada ficam fora
    da grade COM aviso; repo embutido VALIDO idem; .git
    invalido/.GIT (v3.1.3) avisa nomeando a verdade do git
    real (conteudo sobe / trava o add / raiz nao e repo) e a
    varredura DESCE na pasta, porque o conteudo cataloga."""
    base = Path(base)
    avisos = []
    # Raiz: .git valido = repositorio normal, silencio. Invalido
    # ou .GIT = aviso nomeando (nunca afirmar que e repo).
    for nome_git, tem in _gits_invalidos_em(base):
        avisos.append(_aviso_git_invalido("", nome_git, tem,
                                          raiz=True))
    for raiz, dirs, arquivos in os.walk(base):
        rel_raiz = Path(raiz).relative_to(base)
        for nome in sorted(list(dirs)):
            caminho = Path(raiz) / nome
            rel = (rel_raiz / nome).as_posix()
            if nome.lower() == ".git":
                # Interior do .git/.GIT nunca desce (aviso da
                # pasta-mae abaixo/raiz nomeia o estado).
                dirs.remove(nome)
            elif not rel_raiz.parts and nome.lower() in (
                    "backups", ".github"):
                if _eh_link(caminho):
                    avisos.append(
                        "Fora da grade: %s/ e atalho/link "
                        "(symlink/junction); copie de verdade para "
                        "dentro do projeto." % _nome_seguro(rel))
                dirs.remove(nome)
            elif _eh_link(caminho):
                avisos.append(
                    "Fora da grade: %s/ e atalho/link "
                    "(symlink/junction) e nao sobe para o GitHub; "
                    "copie a pasta de verdade para dentro do "
                    "projeto." % _nome_seguro(rel))
                dirs.remove(nome)
            elif _tem_git_dentro(caminho):
                avisos.append(
                    "Fora da grade: %s/ e repo embutido (pasta "
                    "copiada com .git valido dentro): o Git nao "
                    "sobe o conteudo dela como arquivo (vira "
                    "gitlink/404 no site, ou trava o git add se "
                    "ela nao tem commit). Apague o .git de "
                    "dentro de %s (so o .git de dentro dela, nao "
                    "o da raiz do projeto) e gere de novo para "
                    "o conteudo entrar na grade."
                    % (_nome_seguro(rel), _nome_seguro(rel)))
                dirs.remove(nome)
            elif rel_raiz.parts \
                    and nome.lower() in PASTAS_PROIBIDAS_ANINHADAS:
                avisos.append(
                    "Fora da grade: %s/ e subpasta proibida aninhada "
                    "e nao entra na grade." % _nome_seguro(rel))
                dirs.remove(nome)
            else:
                # .git invalido/.GIT dentro desta pasta: avisa e
                # DESCE (conteudo sobe/cataloga, v3.1.3).
                for nome_git, tem in _gits_invalidos_em(caminho):
                    avisos.append(_aviso_git_invalido(
                        rel, nome_git, tem))
        for nome in sorted(arquivos):
            caminho = Path(raiz) / nome
            if nome.lower() == ".git":
                continue  # estado nomeado na pasta-mae/raiz
            if _eh_link(caminho):
                rel = (rel_raiz / nome).as_posix()
                avisos.append(
                    "Fora da grade: %s e atalho/link "
                    "(symlink/junction) e nao sobe para o GitHub; "
                    "copie o arquivo de verdade para dentro do "
                    "projeto." % _nome_seguro(rel))
    return avisos


# Conteudo minimo esperado no .gitignore da raiz (v3.1.2): se
# faltar grupo essencial, o Resumo avisa nomeando e o tamanho do
# site espelha o arquivo REAL (matcher abaixo), nao a promessa.
_ESSENCIAIS_GITIGNORE = (
    ".env", "senha", "token", "segredo", "anota", "password",
    "secret", "credencia", "confidencia", "chave", "api",
    "private", "netrc", "auth", "backup", "manual", "passo_a_passo",
    ".github", ".pdf", ".zip", ".exe", "id_rsa", ".key", ".pem",
    ".aws", ".ssh", ".gitmodules", "__pycache__")


def _gitdir_raiz(base):
    """Gitdir real da raiz (pasta .git, arquivo gitdir: ou
    symlink), ou None se nao e repo valido (v3.1.5)."""
    base = Path(base)
    if not _git_exato_valido(base):
        return None
    entrada = base / ".git"
    try:
        if entrada.is_dir():
            return entrada.resolve()
        texto = _ler_texto_teto(entrada, 4096).strip()
    except OSError:
        return None
    if texto.startswith("gitdir:"):
        destino = texto[len("gitdir:"):].strip()
        if destino:
            return (Path(destino) if os.path.isabs(destino)
                    else (base / destino).resolve())
    return None


def _texto_info_exclude(base):
    """Texto de .git/info/exclude (teto 1 MB) ou "" (v3.1.5).

    Exclude vale localmente igual a padrao do .gitignore
    (precedencia menor que .gitignore da raiz/aninhado):
    pode barrar legitimo e, com negacao, liberar segredo
    que a raiz nao cobre - Resumo avisa e tamanho espelha."""
    gitdir = _gitdir_raiz(base)
    if gitdir is None:
        return ""
    # worktree: info/ mora no commondir
    comum = gitdir
    try:
        if (gitdir / "commondir").is_file():
            destino = _ler_texto_teto(
                gitdir / "commondir", 4096).strip()
            if destino:
                comum = (Path(destino) if os.path.isabs(destino)
                         else (gitdir / destino).resolve())
        return _ler_texto_teto(comum / "info" / "exclude",
                               1_000_000)
    except OSError:
        return ""


def _texto_exclude_global(base):
    """(texto, origem) do gitignore global (v3.1.5).

    core.excludesFile (config do repo/global) ou
    $XDG_CONFIG_HOME/git/ignore (~/.config/git/ignore):
    vale no git add -A deste PC igual a padrao local,
    precedencia MENOR que info/exclude e .gitignore.
    Espelho/sondas contam; Resumo avisa nomeando a origem.
    Sem arquivo/padrao: ("", "")."""
    candidatos = []
    exe = shutil.which("git")
    if exe and _gitdir_raiz(base) is not None:
        try:
            r = subprocess.run(
                [exe, "-C", str(base), "config", "--get",
                 "core.excludesFile"],
                capture_output=True, text=True, timeout=10)
            if r.returncode == 0 and r.stdout.strip():
                candidatos.append(os.path.expanduser(
                    r.stdout.strip()))
        except (OSError, subprocess.SubprocessError):
            pass
    if not candidatos:
        xdg = os.environ.get("XDG_CONFIG_HOME") or os.path.join(
            os.path.expanduser("~"), ".config")
        candidatos.append(os.path.join(xdg, "git", "ignore"))
    for caminho in candidatos:
        try:
            if os.path.isfile(caminho) and not os.path.islink(caminho):
                texto = _ler_texto_teto(Path(caminho), 1_000_000)
                if any(ln.strip() and not ln.lstrip().startswith("#")
                       for ln in texto.splitlines()):
                    return texto, caminho
        except OSError:
            continue
    return "", ""


def _rastreados_git(base):
    """(set de rel rastreados no indice, erro_ou_None).

    Segredo JA RASTREADO sobe no git add -A mesmo com
    .gitignore barrando o nome (v3.1.5): ferramenta consulta
    git ls-files quando a raiz e repo valido, nomeia o
    rastreado que o padrao barraria e o tamanho conta o
    staged real. Sem repo: (set(), None) sem chamar git.
    Git ausente/erro/timeout: erro nomeado, nunca silencio."""
    base = Path(base)
    if _gitdir_raiz(base) is None:
        return set(), None
    exe = shutil.which("git")
    if not exe:
        return set(), ("git nao encontrado neste PC para "
                       "conferir arquivos rastreados")
    try:
        resultado = subprocess.run(
            [exe, "-C", str(base), "ls-files", "-z"],
            capture_output=True, timeout=15)
    except (OSError, subprocess.SubprocessError) as erro:
        return set(), "git ls-files falhou (%s)" % _curto(
            str(erro), 160) if "_curto" in globals() else \
            "git ls-files falhou"
    if resultado.returncode != 0:
        return set(), ("git ls-files recusou (rc=%d): confira "
                       "se a pasta e o repositorio certo"
                       % resultado.returncode)
    nomes = resultado.stdout.decode(
        "utf-8", errors="surrogateescape").split("\0")
    return {nome for nome in nomes if nome}, None


def _estado_gitignore_raiz(base):
    """Estado do .gitignore da raiz: ok|ausente|caixa|pasta|
    ilegivel|divergente, com nome real e grupos faltando.

    Ausente ou outra caixa (.GITIGNORE no Linux/Actions): o Git
    nao le padrao nenhum e senha/.env SOBEM no git add -A - o
    Resumo avisa nomeando e o tamanho conta sem padroes (real).
    Divergente (conteudo minimo faltando): avisa nomeando os
    grupos e o tamanho espelha o arquivo como esta."""
    base = Path(base)
    try:
        filhos = list(base.iterdir())
    except OSError:
        filhos = []
    exato = None
    variantes = []
    for filho in filhos:
        if filho.name == ".gitignore":
            exato = filho
        elif filho.name.lower() == ".gitignore":
            variantes.append(filho.name)
    if exato is None:
        if variantes:
            return {"estado": "caixa", "nome": sorted(variantes)[0],
                    "faltando": [], "texto": None, "sondas": []}
        return {"estado": "ausente", "nome": "", "faltando": [],
                "texto": None}
    if _eh_link(exato):
        # Git nao le .gitignore symlink (unable to access): sem
        # padroes, segredo sobe e o link sobe junto.
        return {"estado": "link", "nome": ".gitignore",
                "faltando": [], "texto": None, "sondas": []}
    if exato.is_dir():
        return {"estado": "pasta", "nome": ".gitignore",
                "faltando": [], "texto": None, "sondas": []}
    try:
        # Teto de leitura (v3.2.0): .gitignore gigante nao
        # entra inteiro nem trava o Resumo; acima do teto o
        # estado e "gigante" e o Resumo declara que NAO
        # afirma a eficacia (negacao depois do teto nao foi
        # lida) em vez de sondar so o comeco e dizer ok.
        texto = _ler_texto_teto(exato, 1_000_001)
    except OSError:
        return {"estado": "ilegivel", "nome": ".gitignore",
                "faltando": [], "texto": None, "sondas": []}
    gigante = len(texto) > 1_000_000
    if gigante:
        texto = texto[:1_000_000]
    # Padroes do pacote usam classes de caixa ([Pp][Aa]...):
    # normaliza para a letra antes de procurar os grupos, senao
    # o .gitignore do proprio pacote pareceria divergente.
    # So linhas de padrao: comentario com as palavras nao conta
    # como padrao presente.
    padroes = "\n".join(
        ln for ln in texto.splitlines()
        if ln.strip() and not ln.lstrip().startswith("#"))
    baixo = re.sub(r"\[([A-Za-z])[A-Za-z]\]", r"\1",
                   padroes).lower()
    faltando = [g for g in _ESSENCIAIS_GITIGNORE if g not in baixo]
    # Eficacia real (v3.1.3): substring presente nao prova nada -
    # negacao posterior (!senha*, !.env, !*) ou padrao inutil
    # ("senha" exato, "/senha*" so na raiz) deixa segredo subir
    # com o estado "ok" antigo. Sondas pelo matcher wildmatch.
    sondas = _sondas_gitignore_ineficazes(
        texto, _texto_info_exclude(base),
        _texto_exclude_global(base)[0])
    estado = ("gigante" if gigante else
              "ineficaz" if sondas else
              "divergente" if faltando else "ok")
    return {"estado": estado, "nome": ".gitignore",
            "faltando": faltando, "texto": texto,
            "sondas": sondas}


def _regex_padrao_gitignore(padrao):
    """Traduz padrao gitignore (wildmatch) para regex ancorada.

    * nao cruza /, **/ cruza zero ou mais pastas, /**/ idem,
    /** no fim e tudo dentro (nao a pasta em si), ? um caractere
    fora de /, [classe] com negacao [!..]/[^..] e faixas."""
    saida = []
    i = 0
    while i < len(padrao):
        c = padrao[i]
        if c == "*":
            if padrao[i:i + 2] == "**":
                if padrao[i:i + 3] == "**/":
                    saida.append("(?:.*/)?")
                    i += 3
                elif i > 0 and padrao[i - 1] == "/" and \
                        i + 2 == len(padrao):
                    saida.append(".*")
                    i += 2
                else:
                    saida.append(".*")
                    i += 2
            else:
                saida.append("[^/]*")
                i += 1
        elif c == "?":
            saida.append("[^/]")
            i += 1
        elif c == "[":
            # Fecha a classe pulando tokens POSIX [:nome:]/
            # [:^nome:] e escapes: o ] interno do token POSIX
            # NAO fecha (v3.1.5). Collating [.x.]/equivalencia
            # [=x=] o git wildmatch NAO tem (v3.1.6, provado
            # contra git check-ignore): sao caracteres literais
            # da classe e o primeiro ] fecha - [[.a.]]X casa
            # a]X/.]X/[]X, nao aX.
            j = i + 1
            if j < len(padrao) and padrao[j] in "!^":
                j += 1
            if j < len(padrao) and padrao[j] == "]":
                j += 1
            fechou = False
            while j < len(padrao):
                if padrao.startswith("[:", j):
                    fim_tok = padrao.find(padrao[j + 1] + "]", j + 2)
                    if fim_tok >= 0:
                        j = fim_tok + 2
                        continue
                if padrao[j] == "\\" and j + 1 < len(padrao):
                    j += 2
                    continue
                if padrao[j] == "]":
                    fechou = True
                    break
                j += 1
            if not fechou:
                saida.append(re.escape(c))
                i += 1
            else:
                classe = padrao[i + 1:j]
                negada = classe[:1] in ("!", "^")
                if negada:
                    classe = classe[1:]
                saida.append(_regex_classe_gitignore(classe, negada))
                i = j + 1
        elif c == "\\" and i + 1 < len(padrao):
            saida.append(re.escape(padrao[i + 1]))
            i += 2
        else:
            saida.append(re.escape(c))
            i += 1
    return re.compile("^" + "".join(saida) + "$")


_POSIX_GITIGNORE = {
    "alpha": "A-Za-z", "digit": "0-9", "alnum": "A-Za-z0-9",
    "upper": "A-Z", "lower": "a-z", "space": " \\t\\n\\v\\f\\r",
    "xdigit": "A-Fa-f0-9", "punct": r"!-/:-@\[-`{-~",
    "cntrl": "\\x00-\\x1f\\x7f", "print": " -~",
    "graph": "!-~", "blank": " \\t"}


def _regex_classe_gitignore(classe, negada):
    """Classe wildmatch -> regex de 1 caractere (v3.1.5).

    Tokens POSIX [:nome:] viram faixas; [:^nome:] e o
    complemento da faixa - dentro de classe maior vira
    alternancia (uniao), e a negacao externa [!..] vira
    lookahead negativo. Collating [.x.]/equivalencia [=x=] o
    git nao suporta: [. e [= sao caracteres literais da
    classe (v3.1.6, igual ao git check-ignore). Sem
    FutureWarning: faixa
    montada escapada, nunca "[[" literal."""
    positivos = []   # conteudos de classe [...]
    negativos = []   # faixas de [:^nome:] (complemento)
    buf = []

    def fechar_buf():
        if buf:
            positivos.append("".join(buf))
            buf.clear()

    i = 0
    while i < len(classe):
        m = re.match(r"\[:(\^?)([a-z]+):\]", classe[i:])
        if m:
            if m.group(1) or m.group(2) not in _POSIX_GITIGNORE:
                # Git wildmatch: [:^nome:] e [:desconhecido:]
                # sao classe invalida - nao casa NADA (provado
                # contra git check-ignore; nao e complemento).
                return "(?!)"
            buf.append(_POSIX_GITIGNORE[m.group(2)])
            i += m.end()
            continue
        c = classe[i]
        # Faixa invertida (v3.1.7, igual ao git wildmatch
        # provado): [t-a] casa SO o primeiro caractere (t),
        # nao a faixa nem '-'/'a'. Sem isto o Python re
        # rejeitava o padrao inteiro e a negacao ![t-a]oken*
        # liberava token.txt em silencio.
        if i + 2 < len(classe) and classe[i + 1] == "-" \
                and classe[i + 2] not in "]\\" \
                and not classe.startswith("[:", i + 2) \
                and ord(c) > ord(classe[i + 2]):
            buf.append(re.escape(c))
            i += 3
            continue
        if c == "\\" and i + 1 < len(classe):
            buf.append(re.escape(classe[i + 1]))
            i += 2
            continue
        if c in "]\\^[" :
            buf.append("\\" + c)
        else:
            buf.append(c)  # faixa a-z e '-' solto preservados
        i += 1
    fechar_buf()
    alternativas = ["[" + conteudo + "]" for conteudo in positivos]
    alternativas += ["[^" + faixa + "]" for faixa in negativos]
    if not alternativas:
        return "(?!)"  # classe vazia nao casa nada
    uniao = (alternativas[0] if len(alternativas) == 1
             else "(?:" + "|".join(alternativas) + ")")
    if negada:
        if not negativos and len(positivos) == 1:
            uniao = "[^" + positivos[0] + "]"
        else:
            uniao = "(?:(?!" + uniao + ")[^/])"
    # Git wildmatch: classe nunca casa ':' nem '/' (provado
    # contra git check-ignore, inclusive [[:punct:]] e [^a]).
    return "(?:(?![/:])" + uniao + ")"


def _padroes_gitignore_com_linha(texto):
    """[(negacao, so_pasta, ancorado, regex, linha_original)]."""
    padroes = []
    for linha in (texto or "").splitlines():
        linha_original = linha.strip()
        if linha.endswith("\r"):
            linha = linha[:-1]
        # Espaco no fim so vale escapado; simples: corta os nao
        # escapados (padroes do pacote nao terminam em espaco).
        linha = linha.rstrip(" ")
        if not linha or linha.startswith("#"):
            continue
        negacao = False
        if linha.startswith("!"):
            negacao = True
            linha = linha[1:]
        elif linha.startswith("\\!") or linha.startswith("\\#"):
            linha = linha[1:]
        so_pasta = linha.endswith("/")
        if so_pasta:
            linha = linha[:-1]
        if not linha:
            continue
        ancorado = "/" in linha
        if linha.startswith("/"):
            linha = linha[1:]
        if not linha:
            continue
        try:
            regex = _regex_padrao_gitignore(linha)
        except re.error:
            continue
        padroes.append((negacao, so_pasta, ancorado, regex,
                        linha_original))
    return padroes


def _padroes_gitignore(texto):
    """[(negacao, so_pasta, ancorado, regex)] do texto .gitignore."""
    return [padrao[:4]
            for padrao in _padroes_gitignore_com_linha(texto)]


def _barrado_padroes(padroes_com_escopo, rel, eh_pasta):
    """Decisao gitignore real p/ rel (arquivo ou pasta): ultimo
    padrao que casa manda; padrao de pasta-pai ja foi aplicado
    na descida (pasta excluida nao re-inclui filho). Escopo =
    pasta do .gitignore (raiz = ""), padrao aninhado so vale
    dentro dela, igual ao Git."""
    decisao = False
    for padrao in padroes_com_escopo:
        escopo, negacao, so_pasta, ancorado, regex = padrao[:5]
        if escopo:
            if rel == escopo:
                continue
            if not rel.startswith(escopo + "/"):
                continue
            sub = rel[len(escopo) + 1:]
        else:
            sub = rel
        if so_pasta and not eh_pasta:
            continue
        alvo = sub if ancorado else sub.rsplit("/", 1)[-1]
        if regex.match(alvo):
            decisao = not negacao
    return decisao


# Nomes-sonda que o .gitignore do pacote TEM de barrar na raiz
# e em subpasta (v3.1.3, expandido v3.1.5: plural/separador/
# caixa/acentos de TODAS as classes - negacao !senhas*/!tokens*/
# !auth-*/!env-* nao escapa mais) e legitimos que TEM de subir
# (inclusive png/css/sw.js/manifest/logo/icons/slides).
def _sondas_barradas():
    nomes = []
    for toco in ("senha", "token", "segredo", "chave", "password",
                 "secret", "credencial", "credential",
                 "confidencial", "anotacao", "autenticacao",
                 "passphrase", "backup"):
        nomes += [toco + ".txt", toco + "s.txt",
                  toco.upper() + ".TXT", toco + "-foo.txt",
                  toco + "_foo.txt", "minha-" + toco + ".txt",
                  toco + "s-foo.txt",
                  # Caixa mista no nome e na extensao (v3.1.7):
                  # negacao POSIX ![[:upper:]]ENHA.txt libera
                  # SENHA.txt/sENHA.txt/Senha.txt/senha.TXT no
                  # git real - a sonda tem de ser esse nome
                  # exato p/ o detector nomear a linha.
                  toco.capitalize() + ".txt",
                  toco[:1] + toco[1:].upper() + ".txt",
                  toco.upper() + ".txt",
                  toco.capitalize() + ".TXT",
                  toco + ".TXT", toco.upper() + ".Txt",
                  toco + ".Txt", toco + ".tXt",
                  toco.capitalize() + "s.txt",
                  toco[:1] + toco[1:].upper() + "s.txt"]
    nomes += [
        "senhas.txt", "SENHAS.TXT", "tokens.txt", "segredos.txt",
        "chaves.txt", "passwords.txt", "secrets.txt",
        "credenciais.txt", "credentials.txt",
        "confidenciais.txt", "anota\u00e7\u00f5es.txt",
        "ANOTA\u00c7\u00c3O.txt", "autentica\u00e7\u00f5es.txt",
        "cred\u00eancias.txt", "confid\u00eancias.txt",
        "api-key.txt", "api_key.txt", "api key.txt",
        "apikey.txt", "private-key.txt", "private_key.txt",
        "auth.txt", "Auth.txt", "aUTH.txt", "AUTH.txt",
        "auth.TXT", "oauth.txt", "Oauth.txt", "oAUTH.txt",
        "env.txt", "Env.txt", "eNV.txt", "ENV.txt",
        "auth-foo.txt", "auth_foo.txt",
        "auth.foo.txt", "auths.txt", "x-auth-foo.txt",
        "oauth.txt", "oauth-foo.txt",
        ".env", ".env.local", "env.local", "env-foo.txt",
        "env_foo.txt", "env.foo.txt", "envs.txt",
        "prod.env", "config.env.local", ".envrc",
        "chave.pem", "cert.key", "cert.pem.bak", "id_rsa",
        "id_rsa.pub", "backup_id_rsa.txt", ".netrc",
        "passwd.txt", "backups-2026.txt", "backup.zip",
        "x.bak", "x.old", "x.zip", "x.pdf", "x.exe", "x.sh",
        "MANUAL.txt", "MANUAIS.txt", "manual.docx",
        "manuais.docx", "PASSO_A_PASSO.txt",
        "passo-a-passo.txt", "desktop.ini", "Thumbs.db",
        ".DS_Store", "grade-2026.js",
        ".aws/credentials", ".ssh/config", "backups/x.js",
        ".github/workflows/outro.yml", "musicas/.github/x.txt",
        "__pycache__/x.pyc",
        # Conteudo de pasta-midia com nome barrado (v3.2.0):
        # a negacao de midia devolve token.mp3 arquivo, nao
        # o texto dentro de pasta com esse nome.
        "senhas.mp3/notas.txt", "token.png/notas.txt",
        "SENHAS.MP3/notas.txt", "MANUAL.txt.mp3/notas.txt",
        "backup.mp3/notas.txt", "env.mp3/notas.txt",
        "confidenciais.jpeg/notas.txt",
        "senhas.mp3/sub/notas.txt"]
    return tuple(dict.fromkeys(nomes))


_SONDAS_BARRADAS = _sondas_barradas()
_SONDAS_LEGITIMAS = (
    "index.html", "style.css", "app.js", "motor.js",
    "grade.js", "programacao.js", "config.js",
    "manifest.webmanifest", "sw.js", "favicon.ico",
    "logo/logo.png", "icons/icon-192.png",
    "icons/icon-512.png", "slides/foto.png",
    "slides/foto.jpg", "musicas/manha/musica.mp3",
    "musicas/LEIA-ME.txt", "chamadas/LEIA-ME.txt",
    "senha-vitoria.mp3", "token.mp3", "confidenciais.mp3",
    "env.mp3", "author.txt", "environment.txt",
    "manualidade.txt", ".gitignore", "CNAME",
    ".github/workflows/gerar-grade.yml")


def _decisao_sonda(padroes, rel):
    """(barrado, linha_responsavel_ou_None) p/ sonda rel.

    Pasta-pai excluida barra o filho sem re-inclusao (igual ao
    Git e a descida do _tamanho_site); responsavel = ultimo
    padrao que casou (negacao que libera ou padrao que barra
    legitimo), p/ o aviso nomear a linha."""
    partes = rel.split("/")
    responsavel = None
    for k in range(1, len(partes)):
        prefixo = "/".join(partes[:k])
        decisao = False
        resp = None
        for padrao in padroes:
            negacao, so_pasta, ancorado, regex, linha = padrao
            alvo = prefixo if ancorado else partes[k - 1]
            if regex.match(alvo):
                decisao = not negacao
                resp = linha
        if decisao:
            return True, resp
    decisao = False
    for padrao in padroes:
        negacao, so_pasta, ancorado, regex, linha = padrao
        if so_pasta:
            continue
        alvo = rel if ancorado else partes[-1]
        if regex.match(alvo):
            decisao = not negacao
            responsavel = linha
    return decisao, responsavel


def _candidato_da_negacao(linha):
    """Nome concreto que uma negacao libera (v3.2.0/v3.2.1).

    Negacao especifica em caixa alternada (!SeNhAs.txt,
    ![Ss]e[Nn]has.txt, !minhas-senhas-banco.txt) nao estava
    nas sondas fixas: o git libera esse nome exato e o
    detector dizia eficaz. Deriva o candidato literal da
    linha para sondar esse nome contra os padroes, mesmo
    SEM arquivo presente no disco. Curinga/classe tambem
    deriva representante (v3.2.1): !minhas-senhas-*.txt ->
    minhas-senhas-banco.txt, !senhas-?.txt -> senhas-x.txt,
    !**/minhas-senhas.txt -> minhas-senhas.txt,
    !senhas/** -> senhas/notas.txt; classe negada escolhe
    caractere FORA da classe. None = linha nao deriva nome
    concreto (vazia/legitima sem cara de segredo)."""
    padrao = linha.strip()
    if not padrao.startswith("!"):
        return None
    padrao = padrao[1:].strip()
    if not padrao:
        return None
    # Escape do gitignore (\!, \#, espaco escapado): o nome
    # concreto e o caractere escapado, sem a barra.
    padrao = re.sub(r"\\(.)", r"\1", padrao)
    padrao = padrao.lstrip("/").rstrip("/")
    if not padrao:
        return None
    # Curingas viram representante concreto que a negacao
    # libera de verdade (sonda sem arquivo presente).
    padrao = padrao.replace("**/", "")
    if padrao.endswith("/**"):
        padrao = padrao[:-3] + "/notas.txt"
    padrao = padrao.replace("**", "banco")
    padrao = padrao.replace("*", "banco")
    padrao = padrao.replace("?", "x")
    # Classe [Ss]/[a-z]/[!a] vira um representante; POSIX
    # [[:upper:]] idem. Classe sem representante aborta.
    saida = []
    i = 0
    while i < len(padrao):
        if padrao[i] == "[":
            fim = padrao.find("]", i + 1)
            if fim < 0:
                return None
            classe = padrao[i + 1:fim]
            if classe.startswith("[:") and classe.endswith(":]"):
                nome_posix = classe[2:-2].lstrip("^")
                representante = {
                    "upper": "A", "lower": "a", "alpha": "a",
                    "digit": "1", "alnum": "a", "space": " ",
                    "xdigit": "a", "punct": ".", "cntrl": "a",
                    "print": "a", "graph": "a", "blank": " ",
                }.get(nome_posix)
                if representante is None:
                    return None
                saida.append(representante)
            else:
                negada = classe[:1] in ("^", "!")
                corpo = classe[1:] if negada else classe
                if not corpo:
                    return None
                if negada:
                    # Representante FORA da classe negada:
                    # [!a]enhas.txt libera senhas.txt, nao
                    # aenhas.txt (v3.2.1).
                    proibidos = set(corpo)
                    representante = next(
                        (c for c in "sSaAxX019._-"
                         if c not in proibidos), None)
                    if representante is None:
                        return None
                    saida.append(representante)
                else:
                    saida.append(corpo[0])
            i = fim + 1
        else:
            saida.append(padrao[i])
            i += 1
    candidato = "".join(saida)
    if not candidato or candidato.endswith("/"):
        return None
    return candidato


def _nome_parece_segredo(rel):
    """Nome real com cara de segredo/manual (v3.2.0).

    Espelho do pacote (_caminho_barrado_gitignore) OU pasta
    com nome de midia+segredo contendo texto (senhas.mp3/
    notas.txt: o .gitignore do pacote barra o conteudo;
    se padrao do dono liberar, o Resumo nomeia o arquivo
    real liberado). Midia exata com
    nome de segredo (senhas.mp3) NAO entra: sobe por desenho
    e ganha aviso qualificado proprio."""
    if _caminho_barrado_gitignore(rel):
        return True
    partes = [p for p in rel.split("/") if p]
    if len(partes) < 2:
        return False
    ultimo = partes[-1].lower()
    if ultimo.endswith(_BARRADO_EXT_OK):
        return False
    for parte in partes[:-1]:
        baixo = parte.lower()
        if baixo.endswith(_BARRADO_EXT_OK) and any(
                toco in baixo for toco in _BARRADO_TOCOS):
            return True
    return False


def _avisos_linhas_negacao_estranhas(texto):
    """Linha ! estranha do .gitignore nomeada (v3.2.0).

    ! sozinho, !!padrao, ! com barra invertida no fim ou
    linha gigante: o git le diferente do que parece (nao
    libera o que o dono pensa, ou libera nome literal com
    !). Aviso nomeando a linha truncada, sem ler alem do
    teto ja aplicado na leitura do arquivo."""
    estranhas = []
    for bruta in texto.splitlines():
        linha = bruta.strip()
        if not linha.startswith("!"):
            continue
        resto = linha[1:]
        motivo = None
        if not resto.strip():
            motivo = "negacao vazia (nao libera nada)"
        elif resto.startswith("!"):
            motivo = ("negacao dupla (o git procura nome "
                      "comecando com ! literal)")
        elif resto.rstrip().endswith("\\"):
            motivo = ("barra invertida no fim (escape de "
                      "espaco/fim que o git le diferente)")
        elif len(bruta) > 1000:
            motivo = "linha gigante (%d caracteres)" % len(bruta)
        if motivo:
            estranhas.append((linha, motivo))
    if not estranhas:
        return []
    exemplos = "; ".join(
        "%r (%s)" % (_curto(linha, 60), motivo)
        for linha, motivo in estranhas[:6])
    return [
        ".gitignore da raiz com %d linha(s) de negacao "
        "estranha(s): %s%s. Confira/apague a linha - negacao "
        "estranha nao libera o que parece e pode liberar "
        "nome literal inesperado no git add -A."
        % (len(estranhas), exemplos,
           "; e mais %d" % (len(estranhas) - 6)
           if len(estranhas) > 6 else "")]


def _sondas_gitignore_ineficazes(texto, texto_exclude="",
                                 texto_global=""):
    """[(sonda, responsavel_ou_motivo)] que o .gitignore falha.

    Segredo que nao barra (negacao posterior/padrao inutil) e
    legitimo barrado (padrao largo demais) - eficacia real pelo
    matcher, nao substring. Responsavel nomeia a negacao/padrao
    quando identificavel; sem padrao casando, procura linha com
    a palavra da sonda que nao casa (padrao inutil)."""
    # Precedencia do Git: info/exclude vale, mas .gitignore
    # (raiz/aninhado) decide depois; negacao no exclude que
    # libera segredo sem padrao da raiz cobrindo = ineficaz
    # nomeando a linha do exclude (v3.1.5).
    padroes = ([(n, p, a, r, "gitignore global: " + linha)
                for n, p, a, r, linha in
                _padroes_gitignore_com_linha(texto_global)]
               + [(n, p, a, r, "info/exclude: " + linha)
                  for n, p, a, r, linha in
                  _padroes_gitignore_com_linha(texto_exclude)]
               + _padroes_gitignore_com_linha(texto))
    falhas = []
    sondas = []
    for nome in _SONDAS_BARRADAS:
        sondas.append((nome, True))
        sondas.append(("musicas/" + nome, True))
    sondas += [(nome, False) for nome in _SONDAS_LEGITIMAS]
    # Negacao especifica (v3.2.0): o nome exato que a linha
    # libera vira sonda - caixa alternada (!SeNhAs.txt) e
    # nome composto (!minhas-senhas-banco.txt) nao escapam
    # da lista fixa. So candidato com cara de segredo e
    # fora de midia legitima (senhas.mp3 sobe por desenho).
    vistos_sonda = {rel for rel, _d in sondas}
    for _n, _p, _a, _r, linha in padroes:
        candidato = _candidato_da_negacao(linha)
        if not candidato or candidato in vistos_sonda:
            continue
        if candidato.lower().endswith(_BARRADO_EXT_OK):
            continue
        if _nome_parece_segredo(candidato):
            sondas.append((candidato, True))
            vistos_sonda.add(candidato)
    # (caminhos com / ja estao em _SONDAS_BARRADAS)
    for rel, deve_barrar in sondas:
        barrado, responsavel = _decisao_sonda(padroes, rel)
        if barrado == deve_barrar:
            continue
        if deve_barrar and responsavel is None:
            # Nenhum padrao casa: acha a linha "quase" (palavra
            # da sonda presente mas padrao inutil, ex.: "senha"
            # exato nao barra senha.txt).
            palavra = re.split(r"[^a-z]+", rel.rsplit("/", 1)[-1]
                               .lower().lstrip("."))[0]
            quase = [linha for _n, _p, _a, _r, linha in padroes
                     if palavra and palavra in re.sub(
                         r"\[([A-Za-z])[A-Za-z]\]", r"\1",
                         linha).lower()]
            responsavel = ("padrao inutil %r nao barra esse nome"
                           % quase[0] if quase else
                           "nenhum padrao barra esse nome")
        elif responsavel is not None:
            responsavel = "linha %r" % responsavel
        falhas.append((rel, responsavel or "sem padrao responsavel"))
    return falhas


def _avisos_workflow(base):
    """Workflow da automacao presente/exato/valido? (v3.1.3)

    Ausente, caixa errada (.GitHub/Workflows/Gerar-Grade.yml),
    arquivo/link no lugar de pasta/arquivo ou conteudo sem o
    minimo (on/jobs/ferramenta --gerar): o GitHub Actions NAO
    roda a automacao e a grade nao regenera sozinha - avisa
    nomeando o estado e a correcao."""
    base = Path(base)
    esperado = [".github", "workflows", "gerar-grade.yml"]
    atual = base
    rel_atual = ""
    for i, parte in enumerate(esperado):
        try:
            filhos = list(atual.iterdir())
        except OSError:
            filhos = []
        exato = next((f for f in filhos if f.name == parte), None)
        if exato is None:
            variante = next(
                (f.name for f in filhos
                 if f.name.lower() == parte.lower()
                 or (parte == "gerar-grade.yml" and f.name.lower()
                     == "gerar-grade.yaml")), None)
            if variante is not None:
                return [
                    "Automacao NAO roda: workflow com caixa "
                    "errada (%s em vez de %s): o GitHub so le o "
                    "caminho exato .github/workflows/"
                    "gerar-grade.yml (minusculo). Renomeie %s "
                    "para %s e envie de novo; sem isso a grade "
                    "nao regenera sozinha no GitHub."
                    % (_nome_seguro(
                        (rel_atual + "/" + variante).strip("/")),
                       "/".join(esperado[:i + 1]),
                       _nome_seguro(variante), parte)]
            return [
                "Automacao NAO roda: .github/workflows/"
                "gerar-grade.yml AUSENTE no projeto: o GitHub "
                "Actions nao regenera a grade sozinho a cada "
                "envio. Restaure a pasta .github do pacote "
                "(caminho exato .github/workflows/"
                "gerar-grade.yml) e envie; ate la, gere a "
                "grade na ferramenta antes de cada envio."]
        rel_atual = (rel_atual + "/" + parte).strip("/")
        ultimo = i == len(esperado) - 1
        if _eh_link(exato):
            return [
                "Automacao NAO roda: %s e atalho/link, nao %s de "
                "verdade: o GitHub Actions nao le workflow por "
                "link. Apague o link e copie %s do pacote de "
                "verdade no caminho exato .github/workflows/"
                "gerar-grade.yml."
                % (rel_atual,
                   "o arquivo" if ultimo else "a pasta",
                   "o arquivo gerar-grade.yml" if ultimo
                   else "a pasta .github")]
        if ultimo and not exato.is_file():
            return [
                "Automacao NAO roda: %s e uma PASTA, nao o "
                "arquivo do workflow. Apague a pasta e restaure "
                "o arquivo .github/workflows/gerar-grade.yml "
                "do pacote." % rel_atual]
        if not ultimo and not exato.is_dir():
            return [
                "Automacao NAO roda: %s e um ARQUIVO, nao a "
                "pasta do workflow. Apague esse arquivo e "
                "restaure a pasta .github/workflows/ com o "
                "gerar-grade.yml do pacote." % rel_atual]
        atual = exato
    # Leitura completa com teto (v3.1.5): comentario de
    # 70 KB antes do conteudo nao engana mais (antes cortava
    # em 64 KB e acusava quebrado/falso positivo), e a
    # checagem e SEMANTICA minima, nao substring: sem push,
    # branches so dev, jobs vazio, if: false, run: echo e
    # YAML quebrado avisam nomeando. Comentario nao conta.
    try:
        tamanho_wf = atual.stat().st_size
    except OSError:
        tamanho_wf = 0
    if tamanho_wf > 1_000_000:
        return [
            "Automacao NAO roda (ou nao gera a grade): "
            ".github/workflows/gerar-grade.yml gigante "
            "(%d bytes, teto de leitura 1 MB): restaure o "
            "workflow do pacote; sem ele o GitHub nao "
            "regenera a grade sozinho." % tamanho_wf]
    try:
        texto = _ler_texto_teto(atual, 1_000_000)
    except OSError:
        texto = ""
    faltando = _workflow_faltando(texto)
    if faltando:
        return [
            "Automacao NAO roda (ou nao gera a grade): "
            ".github/workflows/gerar-grade.yml quebrado/"
            "incompleto - falta %s. Restaure o workflow do "
            "pacote; sem ele o GitHub nao regenera a grade "
            "sozinho." % ", ".join(faltando)]
    return []


def _if_falso_composto(expressao):
    """if do workflow sempre falso, composto inclusive (v3.2.0).

    false, ${{ false }}, guarda && false, false && guarda,
    false || false, !true, comparacao numerica falsa
    (1 == 2) e github.event_name == literal que nunca e
    push/workflow_dispatch desligam job/passo igual ao
    if: false simples - detector nomeia todos."""
    expr = expressao.strip()
    if expr.startswith("${{") and expr.endswith("}}"):
        expr = expr[3:-2].strip()
    baixo = expr.lower()
    if baixo in ("false", "!true", "0", "''", '""'):
        return True
    # && com operando false em qualquer posicao
    partes_e = re.split(r"&&", baixo)
    if len(partes_e) > 1 and any(
            parte.strip().strip("() ") in ("false", "!true")
            for parte in partes_e):
        return True
    # || so com operandos falsos
    partes_ou = re.split(r"\|\|", baixo)
    if len(partes_ou) > 1 and all(
            parte.strip().strip("() ") in ("false", "!true")
            for parte in partes_ou):
        return True
    m_num = re.fullmatch(
        r"\(?\s*([0-9]+(?:\.[0-9]+)?)\s*"
        r"(==|!=|<=|>=|<|>)\s*([0-9]+(?:\.[0-9]+)?)\s*\)?",
        baixo)
    if m_num:
        esq = float(m_num.group(1))
        dir_ = float(m_num.group(3))
        op = m_num.group(2)
        vale = {"==": esq == dir_, "!=": esq != dir_,
                "<": esq < dir_, ">": esq > dir_,
                "<=": esq <= dir_, ">=": esq >= dir_}[op]
        return not vale
    # Comparacao de textos literais sempre falsa (v3.2.1):
    # 'a' == 'b', "main" != "main".
    m_txt = re.fullmatch(
        r"\(?\s*(['\"])([^'\"]*)\1\s*(==|!=)\s*"
        r"(['\"])([^'\"]*)\4\s*\)?", baixo)
    if m_txt:
        igual = m_txt.group(2) == m_txt.group(5)
        return not igual if m_txt.group(3) == "==" else igual
    # Com || pode haver alternativa viva (== 'schedule' ||
    # == 'push' roda no push): so afirma falso sem ||, ou
    # com && false ja tratado acima.
    if "||" not in baixo:
        m_evento = re.search(
            r"github\.event_name\s*==\s*['\"]([^'\"]+)['\"]",
            baixo)
        if m_evento and m_evento.group(1) not in (
                "push", "workflow_dispatch"):
            return True
        # event_name != 'push': o envio nunca roda (v3.2.1).
        if re.search(
                r"github\.event_name\s*!=\s*['\"]push['\"]",
                baixo):
            return True
        # Branch fixa que nao e main/master no if: push em
        # main/master nunca passa (v3.2.1).
        m_ref = re.search(
            r"github\.(?:ref_name|ref)\s*==\s*['\"]"
            r"(?:refs/heads/)?([^'\"]+)['\"]", baixo)
        if m_ref and m_ref.group(1) not in ("main", "master"):
            return True
    return False


def _workflow_faltando(texto):
    """Faltas semanticas do workflow (v3.1.5), sem parser YAML.

    Le indentacao/secoes: on.push (branches main/master ou
    sem filtro), jobs nao-vazio, comando run de verdade
    (python Montar_Programacao.pyw --gerar, nao echo/comentario),
    sem if: false matando o job/passo e sem YAML quebrado
    obvio (tab, linha sem :, colchete aberto, jobs vazio)."""
    linhas = []  # (indent, conteudo, bloco_run)
    bloco_indent = None
    bloco_run = False
    quebrado = []
    for bruta in texto.splitlines():
        if "\t" in bruta[:len(bruta) - len(bruta.lstrip())]:
            quebrado.append("YAML valido (tab na indentacao)")
        conteudo = bruta.strip()
        if not conteudo or conteudo.startswith("#"):
            continue
        indent = len(bruta) - len(bruta.lstrip(" "))
        if bloco_indent is not None and indent > bloco_indent:
            linhas.append((indent, conteudo, bloco_run))
            continue
        bloco_indent = None
        bloco_run = False
        # comentario inline fora de aspas nao conta
        sem_comentario = re.sub(r"\s+#.*$", "", conteudo)
        linhas.append((indent, sem_comentario, False))
        m_bloco = re.match(r"^(-\s*)?([A-Za-z0-9_-]+)\s*:\s*"
                           r"[|>][+-]?\s*$", sem_comentario)
        if m_bloco:
            bloco_indent = indent
            bloco_run = m_bloco.group(2) == "run"
    if not linhas:
        return ["conteudo do workflow (arquivo vazio/so comentario)"]
    # YAML quebrado obvio fora de bloco escalar
    for indent, conteudo, em_bloco in linhas:
        if em_bloco:
            continue
        if conteudo.startswith("- "):
            resto = conteudo[2:].strip()
            if resto and ":" not in resto and not resto.startswith(
                    ("'", '"', "[", "{")):
                continue  # item de lista simples (branch/path)
            continue
        if ":" not in conteudo:
            quebrado.append("YAML valido (linha sem ':' : %s)"
                            % _curto(conteudo, 60))
            break
        valor = conteudo.split(":", 1)[1]
        if valor.count("[") > valor.count("]") or \
                valor.count("{") > valor.count("}"):
            quebrado.append("YAML valido (colchete/chave aberto)")
            break
    def secao(nome):
        """Linhas filhas da chave de topo nome (indent maior)."""
        saida = []
        dentro = False
        for indent, conteudo, em_bloco in linhas:
            if indent == 0 and not em_bloco:
                dentro = bool(re.match(
                    r"^(?:\"%s\"|%s)\s*:" % (nome, nome),
                    conteudo))
                if dentro:
                    saida.append((indent, conteudo, em_bloco))
                continue
            if dentro:
                saida.append((indent, conteudo, em_bloco))
        return saida
    faltando = list(dict.fromkeys(quebrado))
    branches_push = []
    # Todas as branches do filtro (v3.2.1): destino fixo so
    # vale se o push dispara SO naquela branch; multiplas/
    # curinga/sem filtro com destino fixo avisa. None = sem
    # filtro de branches (dispara em qualquer branch).
    branches_todas = None
    # --- gatilho on.push ---
    on_linhas = secao("on")
    if not on_linhas:
        faltando.append("gatilho on:")
    else:
        cabeca_on = on_linhas[0][1]
        valor_on = cabeca_on.split(":", 1)[1].strip()
        tem_push = ("push" in valor_on) or any(
            re.match(r"^push\s*:", c) for _i, c, b in on_linhas[1:]
            if not b)
        if not tem_push:
            faltando.append(
                "gatilho on.push (sem push a grade nao regenera "
                "a cada envio; workflow_dispatch sozinho nao "
                "automatiza)")
        else:
            # branches do push: inline ou lista
            branches = None
            branches_ignore = None
            paths_push = None
            paths_ignore_push = None
            em_push = False
            em_branches = False
            em_ignore = False
            em_paths = False
            em_paths_ignore = False
            for indent, conteudo, em_bloco in on_linhas[1:]:
                if em_bloco:
                    continue
                if re.match(r"^push\s*:", conteudo):
                    em_push = True
                    continue
                if em_push and indent <= 2 and re.match(
                        r"^[A-Za-z0-9_-]+\s*:", conteudo) and \
                        not conteudo.startswith("-"):
                    # outra chave do on no mesmo nivel do push
                    if not re.match(r"^(branches|branches-ignore|"
                                    r"paths|paths-ignore|tags|"
                                    r"types)\s*:", conteudo):
                        em_push = False
                if not em_push:
                    continue
                m_br = re.match(r"^branches\s*:\s*(.*)$", conteudo)
                m_ig = re.match(r"^branches-ignore\s*:\s*(.*)$",
                                conteudo)
                m_pa = re.match(r"^paths\s*:\s*(.*)$", conteudo)
                m_pi = re.match(r"^paths-ignore\s*:\s*(.*)$",
                                conteudo)
                if m_pa:
                    em_paths, em_paths_ignore = True, False
                    em_branches = em_ignore = False
                    paths_push = re.findall(
                        r"[^\s,\[\]]+", m_pa.group(1))
                    continue
                if m_pi:
                    em_paths_ignore, em_paths = True, False
                    em_branches = em_ignore = False
                    paths_ignore_push = re.findall(
                        r"[^\s,\[\]]+", m_pi.group(1))
                    continue
                if m_br:
                    em_branches, em_ignore = True, False
                    branches = re.findall(
                        r"[A-Za-z0-9_./*-]+", m_br.group(1))
                    continue
                if m_ig:
                    em_ignore, em_branches = True, False
                    branches_ignore = re.findall(
                        r"[A-Za-z0-9_./*-]+", m_ig.group(1))
                    continue
                if conteudo.startswith("- "):
                    item = conteudo[2:].strip().strip(chr(39)+chr(34))
                    if em_branches and branches is not None:
                        branches.append(item)
                    elif em_ignore and branches_ignore is not None:
                        branches_ignore.append(item)
                    elif em_paths and paths_push is not None:
                        paths_push.append(item)
                    elif em_paths_ignore and paths_ignore_push is not None:
                        paths_ignore_push.append(item)
                    continue
                if re.match(r"^[A-Za-z0-9_-]+\s*:", conteudo):
                    em_branches = em_ignore = False
                    em_paths = em_paths_ignore = False
            if branches:
                limpos = [b.strip(chr(39)+chr(34)) for b in branches]
                branches_todas = limpos
                branches_push = [b for b in limpos
                                 if b in ("main", "master")]
                if not any(b in ("main", "master", "*", "**")
                           or b.endswith("/*") for b in limpos):
                    faltando.append(
                        "push em main/master (branches so tem %s; "
                        "envio na branch padrao nao dispara)"
                        % ", ".join(limpos[:4]))
            # Combinacao proibida (v3.2.1): branches +
            # branches-ignore (idem paths + paths-ignore
            # abaixo) o GitHub nao aceita no mesmo evento -
            # o workflow nao roda como o dono espera.
            if branches is not None and \
                    branches_ignore is not None:
                faltando.append(
                    "push sem branches E branches-ignore "
                    "juntos (o GitHub nao aceita os dois no "
                    "mesmo evento e a automacao nao roda; "
                    "deixe so branches: [main, master])")
            if branches_ignore:
                # Qualquer main/master barrada (literal ou
                # curinga ma*/main*/*) avisa: se a branch
                # padrao e essa, o envio nao dispara.
                def _casa_branch(padrao_branch, nome_branch):
                    regex_branch = re.escape(
                        padrao_branch).replace(
                            r"\*", ".*").replace(r"\?", ".")
                    return bool(re.fullmatch(
                        regex_branch, nome_branch))
                barradas_ignore = [
                    nome_b for nome_b in ("main", "master")
                    if any(_casa_branch(
                        b.strip(chr(39) + chr(34)), nome_b)
                        for b in branches_ignore)]
                if barradas_ignore:
                    faltando.append(
                        "push em main/master (branches-ignore "
                        "barra %s: envio nessa branch nao "
                        "dispara a automacao; apague o "
                        "branches-ignore)"
                        % " e ".join(barradas_ignore))
            def _cobre_mp3(padroes_paths):
                return any(
                    ".mp3" in item.lower()
                    or item.strip() in ("**", "**/*", "*")
                    for item in padroes_paths)
            def _padroes_limpos(padroes_paths):
                return [item.strip().strip(chr(39) + chr(34))
                        for item in padroes_paths]
            def _regex_path(padrao_path):
                """Glob de paths do GitHub -> regex (v3.2.0).

                ** cruza pasta (e **/ casa zero pasta), * e ?
                nao cruzam /, [classe] vale; padrao sem /
                casa so na raiz. Caixa exata, igual ao
                filtro do GitHub."""
                saida = []
                i = 0
                while i < len(padrao_path):
                    c = padrao_path[i]
                    if padrao_path.startswith("**/", i):
                        saida.append("(?:.*/)?")
                        i += 3
                    elif padrao_path.startswith("**", i):
                        saida.append(".*")
                        i += 2
                    elif c == "*":
                        saida.append("[^/]*")
                        i += 1
                    elif c == "?":
                        saida.append("[^/]")
                        i += 1
                    elif c == "[":
                        fim = padrao_path.find("]", i + 1)
                        if fim < 0:
                            saida.append(re.escape(c))
                            i += 1
                        else:
                            classe = padrao_path[i + 1:fim]
                            if classe.startswith("!"):
                                classe = "^" + classe[1:]
                            saida.append("[%s]" % classe)
                            i = fim + 1
                    else:
                        saida.append(re.escape(c))
                        i += 1
                return re.compile("^" + "".join(saida) + "$")
            if paths_push is not None:
                # Representantes COMPLETOS (v3.2.0): tudo que
                # a promessa diz disparar - MP3 raiz e
                # subpasta nas 4 caixas, slides em caixa
                # mista, config/programacao/grade/ferramenta/
                # workflow. Ultimo padrao que casa decide
                # (negacao posterior exclui, igual ao GitHub);
                # representante sem positivo ou negado no fim
                # nomeia o que nao dispara.
                representantes = (
                    ["nova" + caixa for caixa in
                     (".mp3", ".Mp3", ".mP3", ".MP3")]
                    + ["musicas/nova" + caixa for caixa in
                       (".mp3", ".Mp3", ".mP3", ".MP3")]
                    + ["slides/nova.png", "Slides/nova.png",
                       "SLIDES/nova.png", "config.js",
                       "programacao.js", "grade.js",
                       "Montar_Programacao.pyw",
                       ".github/workflows/gerar-grade.yml"])
                compilados = []
                for item_path in _padroes_limpos(paths_push):
                    negado_path = item_path.startswith("!")
                    pad_path = (item_path[1:] if negado_path
                                else item_path)
                    if pad_path:
                        compilados.append(
                            (item_path, negado_path,
                             _regex_path(pad_path)))
                nao_dispara = []
                for representante in representantes:
                    decisao_path = None
                    linha_path = None
                    for item_path, negado_path, regex_path \
                            in compilados:
                        if regex_path.match(representante):
                            decisao_path = not negado_path
                            linha_path = item_path
                    if decisao_path is not True:
                        nao_dispara.append(
                            (representante, linha_path))
                if nao_dispara:
                    faltando.append(
                        "paths do push cobrindo tudo que "
                        "dispara a automacao (nao dispara: %s%s; "
                        "pasta/MP3 em subpasta/slide/config novo "
                        "sem disparar deixa a grade velha; "
                        "restaure os paths do pacote)"
                        % ("; ".join(
                            "%s%s" % (
                                rep,
                                " (negado por %s)" % linha
                                if linha else " (sem padrao)")
                            for rep, linha in nao_dispara[:8]),
                           "; e mais %d representante(s)"
                           % (len(nao_dispara) - 8)
                           if len(nao_dispara) > 8 else ""))
            if paths_push is not None and \
                    paths_ignore_push is not None:
                faltando.append(
                    "push sem paths E paths-ignore juntos "
                    "(o GitHub nao aceita os dois no mesmo "
                    "evento e a automacao nao roda; deixe so "
                    "os paths do pacote)")
            if paths_ignore_push:
                # Representantes igual aos paths (v3.2.1):
                # paths-ignore de config/slides/ferramenta
                # tambem mata o disparo, nao so MP3. Negacao
                # dentro do paths-ignore re-inclui (ultimo
                # padrao que casa decide).
                representantes_ignore = (
                    ["nova" + caixa for caixa in
                     (".mp3", ".Mp3", ".mP3", ".MP3")]
                    + ["musicas/nova" + caixa for caixa in
                       (".mp3", ".Mp3", ".mP3", ".MP3")]
                    + ["slides/nova.png", "Slides/nova.png",
                       "SLIDES/nova.png", "config.js",
                       "programacao.js", "grade.js",
                       "Montar_Programacao.pyw",
                       ".github/workflows/gerar-grade.yml"])
                compilados_ignore = []
                for item_ig in _padroes_limpos(
                        paths_ignore_push):
                    negado_ig = item_ig.startswith("!")
                    pad_ig = item_ig[1:] if negado_ig \
                        else item_ig
                    if pad_ig:
                        compilados_ignore.append(
                            (item_ig, negado_ig,
                             _regex_path(pad_ig)))
                barrados_ignore = []
                for representante in representantes_ignore:
                    decisao_ig = None
                    linha_ig = None
                    for item_ig, negado_ig, regex_ig in \
                            compilados_ignore:
                        if regex_ig.match(representante):
                            decisao_ig = not negado_ig
                            linha_ig = item_ig
                    if decisao_ig is True:
                        barrados_ignore.append(
                            (representante, linha_ig))
                if barrados_ignore:
                    faltando.append(
                        "push sem paths-ignore barrando o "
                        "que dispara (paths-ignore barra: "
                        "%s%s; envio so com isso nao regenera "
                        "a grade; apague o paths-ignore)"
                        % ("; ".join(
                            "%s (por %s)" % (rep, linha)
                            for rep, linha
                            in barrados_ignore[:8]),
                           "; e mais %d representante(s)"
                           % (len(barrados_ignore) - 8)
                           if len(barrados_ignore) > 8
                           else ""))
    # --- jobs + run de verdade ---
    jobs_linhas = secao("jobs")
    if not jobs_linhas:
        faltando.append("jobs:")
    else:
        valor_jobs = jobs_linhas[0][1].split(":", 1)[1].strip()
        filhos = [c for i, c, b in jobs_linhas[1:] if not b]
        if valor_jobs in ("{}", "[]", "null", "~") or not filhos:
            faltando.append("jobs com pelo menos um job (jobs vazio)")
        comandos_gerar = 0
        ifs_falsos = 0
        # If falso so desliga a automacao se for do JOB ou
        # de passo essencial (checkout/gerar/commit/push);
        # if: false em passo alheio (debug/echo) nao e
        # falso positivo (v3.2.1).
        _passos_wf = []
        _passo_atual = None
        for _ind_p, _cont_p, _bloco_p in jobs_linhas[1:]:
            if not _bloco_p and _cont_p.startswith("- ") \
                    and _ind_p >= 4:
                _passo_atual = [_ind_p, [_cont_p]]
                _passos_wf.append(_passo_atual)
            elif _passo_atual is not None and \
                    _ind_p > _passo_atual[0]:
                _passo_atual[1].append(_cont_p)
            elif _ind_p <= 4:
                _passo_atual = None
        _texto_passos = ["\n".join(linhas_p).lower()
                         for _ind_p, linhas_p in _passos_wf]

        def _if_essencial(indent_if, conteudo_if):
            for (_ind_p, linhas_p), texto_p in zip(
                    _passos_wf, _texto_passos):
                if conteudo_if in linhas_p:
                    return bool(re.search(
                        r"montar_programacao\.pyw[^\n]*--gerar"
                        r"|git\s+(commit|push)\b"
                        r"|actions/checkout"
                        r"|actions/setup-python", texto_p))
            return True  # if do job (fora de passo)
        for indent, conteudo, em_bloco in jobs_linhas[1:]:
            m_if = re.match(r"^(-\s*)?if\s*:\s*(.+)$", conteudo)
            if m_if and not em_bloco and \
                    _if_falso_composto(m_if.group(2)) and \
                    _if_essencial(indent, conteudo):
                ifs_falsos += 1
            comando = None
            if em_bloco:
                comando = conteudo
            else:
                m_run = re.match(r"^(-\s*)?run\s*:\s*(.+)$",
                                 conteudo)
                if m_run:
                    comando = m_run.group(2).strip()
            if comando:
                # Segmentos de shell: "if ! echo python ... --gerar"
                # e echo, nao gera (v3.1.5); segmento de verdade
                # depois de ;/&& conta.
                for segmento in re.split(r";|&&|\|\|", comando):
                    baixo = re.sub(
                        r"^\s*(?:if\s+!?\s*|then\s+|else\s+|"
                        r"elif\s+!?\s*|!\s*)", "",
                        segmento.strip().lower())
                    if baixo.startswith(("echo ", "echo\t",
                                         "printf ", "#")):
                        continue
                    if "montar_programacao.pyw" in baixo and \
                            "--gerar" in baixo and re.search(
                            r"(python3?|py)\b[^|;&]*"
                            r"montar_programacao\.pyw", baixo):
                        comandos_gerar += 1
        if not comandos_gerar:
            faltando.append(
                "comando run de verdade gerando a grade "
                "(python Montar_Programacao.pyw --gerar; "
                "echo/comentario nao gera)")
        elif ifs_falsos:
            faltando.append(
                "job/passo sem if: false (if: false desliga a "
                "automacao mesmo com o comando certo)")
    # Promessa central (v3.1.5): permissao de escrita, guarda
    # anti-loop (actor + [skip ci]), commit/push de verdade sem
    # force, credencial persistida, branch do push e tetos que
    # nao matem a corrida. Workflow editado/plantado quebrado
    # nesses pontos avisa nomeando; o do pacote passa limpo.
    texto_util = "\n".join(
        c for _i, c, _b in linhas
        if not c.strip().startswith("#"))
    baixo_util = texto_util.lower()
    if not re.search(r"(?m)^\s*permissions\s*:", texto_util):
        faltando.append(
            "permissions: contents: write (sem permissao "
            "declarada o robo pode nao conseguir commitar a "
            "grade, conforme o padrao do repositorio)")
    elif re.search(r"contents\s*:\s*(read|none)\b", baixo_util) \
            or re.search(
                r"permissions\s*:\s*(read-all\b|none\b|\{\s*\})",
                baixo_util):
        faltando.append(
            "permissions: contents: write (permissao atual e "
            "somente leitura: o robo gera mas nao commita a "
            "grade)")
    elif not re.search(r"contents\s*:\s*write\b", baixo_util) \
            and not re.search(r"permissions\s*:\s*write-all\b",
                              baixo_util):
        faltando.append(
            "permissions: contents: write (permissions sem "
            "contents: write nao garante o commit da grade)")
    if re.search(r"github\.actor\s*==\s*['\"]github-actions",
                 baixo_util):
        faltando.append(
            "guarda anti-loop correta (if: github.actor != "
            "'github-actions[bot]'; invertida, so o robo roda "
            "e o envio humano nao gera)")
    elif not re.search(
            r"(?m)^\s*(?:-\s*)?if\s*:.*github\.actor\s*!=",
            baixo_util):
        faltando.append(
            "guarda anti-loop do actor no if (if: "
            "github.actor != 'github-actions[bot]'; actor "
            "citado em echo/env/comentario nao guarda nada e "
            "o commit do robo pode redisparar a automacao)")
    comandos_run = []
    for _indent, conteudo, em_bloco in linhas:
        if em_bloco:
            comandos_run.append(conteudo)
        else:
            m_run2 = re.match(r"^(-\s*)?run\s*:\s*(.+)$", conteudo)
            if m_run2:
                comandos_run.append(m_run2.group(2).strip())
    comandos_reais = [
        c for c in comandos_run
        if not c.lower().startswith(("echo ", "echo\t", "printf ",
                                     "#"))]
    texto_run = "\n".join(comandos_reais).lower()
    if not any("[skip ci]" in c.lower() and
               re.search(r"\bgit\s+commit\b", c.lower())
               for c in comandos_reais):
        faltando.append(
            "[skip ci] na mensagem do commit do robo (sem ele "
            "o commit da grade pode redisparar a automacao)")
    if not re.search(r"\bgit\s+commit\b", texto_run):
        faltando.append(
            "git commit de verdade no run (echo commit nao "
            "commita a grade gerada)")
    if not re.search(r"\bgit\s+push\b", texto_run):
        faltando.append(
            "git push de verdade no run (sem push a grade "
            "gerada morre no runner e nao chega ao site)")
    if re.search(r"\bgit\s+push\b[^\n]*(--force\b|"
                 r"--force-with-lease\b|\s-f\b)", texto_run):
        faltando.append(
            "git push sem --force (force apaga envio humano "
            "que entrou no meio da corrida)")
    if re.search(r"persist-credentials\s*:\s*false\b",
                 baixo_util):
        faltando.append(
            "checkout com credencial persistida "
            "(persist-credentials: false impede o git push "
            "do robo)")
    # Destino fixo x branches do push (v3.2.1): BRANCH/ref/
    # refspec fixo so vale se o push dispara SO naquela
    # branch. Branches multiplas [main, master], curinga
    # [*] ou sem filtro com destino fixo main: envio em
    # master/outra branch gera e commita em main (errado).
    def _problema_destino_fixo(nome_destino):
        nome = nome_destino.strip().strip("'\"")
        for prefixo_ref in ("refs/heads/",
                            "refs/remotes/origin/"):
            if nome.startswith(prefixo_ref):
                nome = nome[len(prefixo_ref):]
        if nome not in ("main", "master"):
            return "destino fixo %s" % nome
        if branches_todas is None:
            return ("destino fixo %s mas o push nao tem "
                    "filtro de branches (dispara em qualquer "
                    "branch e a grade iria sempre para %s)"
                    % (nome, nome))
        if branches_todas != [nome]:
            return ("destino fixo %s mas o push dispara em "
                    "%s (envio na outra branch commitaria a "
                    "grade em %s)"
                    % (nome, "/".join(branches_todas[:4]), nome))
        return None

    # Env definidos no workflow (job/step/workflow), p/
    # resolver destino $VAR/${{ env.VAR }} (v3.2.1).
    _env_definidos = {}
    _indent_env = None
    for _ind_e, _cont_e, _bloco_e in linhas:
        if _bloco_e:
            continue
        if re.match(r"^(-\s*)?env\s*:\s*$", _cont_e):
            _indent_env = _ind_e
            continue
        if _indent_env is not None:
            if _ind_e <= _indent_env:
                _indent_env = None
            else:
                m_env = re.match(
                    r"^([A-Za-z_][A-Za-z0-9_]*)\s*:\s*(.+)$",
                    _cont_e)
                if m_env:
                    _env_definidos.setdefault(
                        m_env.group(1), []).append(
                            m_env.group(2).strip())

    def _problema_destino_token(token):
        """Motivo se token de destino nao e a branch do envio."""
        token = token.strip().strip("'\"").rstrip(");")
        if not token or token in ("HEAD", "."):
            return None
        if "github.ref_name" in token:
            return None
        m_var = re.fullmatch(
            r"\$\{\{\s*env\.([A-Za-z_][A-Za-z0-9_]*)"
            r"\s*\}\}", token) or re.fullmatch(
            r"\$\{?([A-Za-z_][A-Za-z0-9_]*)\}?", token)
        if m_var:
            nome_var = m_var.group(1)
            valores_var = _env_definidos.get(nome_var)
            if not valores_var:
                return ("destino $%s sem env definido "
                        "(branch vazia no push/fetch)"
                        % nome_var)
            for valor_var in valores_var:
                problema_var = _problema_destino_token(
                    valor_var)
                if problema_var:
                    return ("destino via env %s: %s"
                            % (nome_var, problema_var))
            return None
        if "${{" in token:
            m_lit = re.search(
                r"\$\{\{\s*['\"]([^'\"]+)['\"]\s*\}\}",
                token)
            if m_lit:
                return _problema_destino_fixo(m_lit.group(1))
            if "github.base_ref" in token or \
                    "github.head_ref" in token:
                return ("destino base_ref/head_ref (vazio "
                        "em push)")
            return ("destino em expressao sem "
                    "github.ref_name (%s)"
                    % _curto(token, 40))
        if "$" in token:
            return ("destino com variavel nao resolvida "
                    "(%s)" % _curto(token, 40))
        return _problema_destino_fixo(token)

    # BRANCH env cruzado (v3.2.0): TODAS as definicoes
    # (job env + step env sobrescrevendo), cruzadas com as
    # branches do push; expressao literal/base_ref tambem.
    definicoes_branch = re.findall(
        r"(?m)^\s*BRANCH\s*:\s*(.+?)\s*$", texto_util)
    for valor_branch in definicoes_branch:
        valor_limpo = valor_branch.strip().strip("'\"")
        motivo_branch = None
        if "${{" in valor_branch:
            if "github.ref_name" in valor_branch:
                continue
            m_literal = re.search(
                r"\$\{\{\s*['\"]([^'\"]+)['\"]\s*\}\}",
                valor_branch)
            if m_literal:
                valor_limpo = m_literal.group(1)
                problema_lit = _problema_destino_fixo(
                    valor_limpo)
                if problema_lit is None:
                    continue
                motivo_branch = ("expressao literal: "
                                 + problema_lit)
            elif "github.base_ref" in valor_branch or \
                    "github.head_ref" in valor_branch:
                motivo_branch = ("base_ref/head_ref (vazio em "
                                 "push, nao e a branch do envio)")
            else:
                motivo_branch = ("expressao sem github.ref_name "
                                 "(%s)" % _curto(valor_branch, 40))
        else:
            problema_fixo = _problema_destino_fixo(
                valor_limpo)
            if problema_fixo:
                motivo_branch = "BRANCH " + problema_fixo
        if motivo_branch:
            faltando.append(
                "BRANCH do push sendo a branch do envio "
                "(%s: a grade iria para a branch errada; use "
                "BRANCH: ${{ github.ref_name }})"
                % _curto(motivo_branch, 80))
    if re.search(r"\$\{?BRANCH\b", texto_util) and \
            not definicoes_branch:
        faltando.append(
            "BRANCH definido no env (o run usa $BRANCH mas "
            "nenhum env define BRANCH: push/fetch com branch "
            "vazia falha e a grade nao commita)")
    if re.search(r"cancel-in-progress\s*:\s*true\b", baixo_util):
        faltando.append(
            "concurrency sem cancel-in-progress (cancelar no "
            "meio pode matar a geracao/commit da grade)")
    m_timeout = re.search(r"timeout-minutes\s*:\s*([0-9]+)",
                          baixo_util)
    if m_timeout and int(m_timeout.group(1)) < 5:
        faltando.append(
            "timeout-minutes folgado (atual %s min: varredura "
            "de MP3 pode estourar e a grade nao commita)"
            % m_timeout.group(1))
    # Destino literal/env/refspec errado (v3.1.6/v3.2.1):
    # checkout ref: dev, ref: ${{ env.DESTINO }} com
    # DESTINO fixo, push HEAD:dev, HEAD:$DESTINO,
    # +HEAD:main (force no refspec), :dev (apaga branch),
    # fetch/reset de branch fixa: gera/commita na branch
    # errada e o site fica com grade velha em silencio.
    for m_ref in re.finditer(
            r"(?m)^\s*ref\s*:\s*(.+?)\s*$", texto_util):
        destino = m_ref.group(1).strip()
        problema_ref = _problema_destino_token(destino)
        if problema_ref:
            faltando.append(
                "checkout na branch do envio (%s: o robo "
                "baixaria a branch errada e a grade do site "
                "nao regenera; use ref: ${{ "
                "github.ref_name }})"
                % _curto(problema_ref, 110))
    for comando in comandos_reais:
        for m_push in re.finditer(
                r"\bgit\s+push\b([^\n;|&]*)", comando):
            resto_push = m_push.group(1).strip()
            tokens_push = [
                parte.strip("'\"")
                for parte in resto_push.split()
                if parte.strip("'\"")]
            # Opcoes com valor separado nao sao destino.
            tokens_limpos = []
            pular_proximo = False
            for token_push in tokens_push:
                if pular_proximo:
                    pular_proximo = False
                    continue
                if token_push in ("--repo", "--push-option",
                                  "-o"):
                    pular_proximo = True
                    continue
                if token_push.startswith("-"):
                    continue
                tokens_limpos.append(token_push)
            refspecs = tokens_limpos[1:] \
                if tokens_limpos and tokens_limpos[0] in (
                    "origin", "upstream") else tokens_limpos
            for refspec in refspecs:
                if refspec.startswith("+"):
                    faltando.append(
                        "git push sem force no refspec "
                        "(%s: o + forca o push e apaga envio "
                        "humano que entrou no meio)"
                        % _curto(refspec, 40))
                    refspec = refspec[1:]
                if refspec.startswith(":"):
                    faltando.append(
                        "git push sem apagar branch "
                        "(refspec %s apaga a branch remota; "
                        "use HEAD:$BRANCH)"
                        % _curto(refspec, 40))
                    continue
                destino_push = refspec.split(":", 1)[1] \
                    if ":" in refspec else refspec
                if destino_push in ("HEAD",):
                    continue
                problema_push = _problema_destino_token(
                    destino_push)
                if problema_push:
                    faltando.append(
                        "git push para a branch do envio "
                        "(%s: a grade iria para a branch "
                        "errada e o site nao atualiza; use "
                        "HEAD:$BRANCH com BRANCH da branch "
                        "do envio)"
                        % _curto(problema_push, 110))
        # fetch/reset/checkout/switch de branch fixa ou
        # via env: a ponta baixada nao e a do envio.
        for m_fetch in re.finditer(
                r"\bgit\s+(?:fetch\s+\S+\s+|"
                r"reset\s+--hard\s+origin/|"
                r"(?:checkout|switch)\s+(?!-))"
                r"([^\s;|&)]+)", comando):
            alvo_fetch = m_fetch.group(1).strip("'\"")
            problema_fetch = _problema_destino_token(
                alvo_fetch)
            if problema_fetch:
                faltando.append(
                    "fetch/reset na branch do envio (%s: "
                    "o robo geraria a grade da branch "
                    "errada; use $BRANCH da branch do envio)"
                    % _curto(problema_fetch, 110))
    return list(dict.fromkeys(faltando))


def _avisos_gitignore_e_segredo(base):
    """Avisos v3.0.5: .gitignore aninhado e pasta palavra-segredo.

    .gitignore aninhado presente no disco pode NEGAR os padroes da
    raiz localmente (ex.: musicas/copiada/.gitignore com !* faz
    senha.txt/.env entrarem no git add -A) mesmo barrado de subir
    pelo .gitignore da raiz - limite honesto: apague o aninhado e
    confira git status. Pasta com palavra de segredo no nome e MP3
    dentro nao sobe pelo .gitignore: avisa para renomear em vez de
    a musica sumir no GitHub em silencio."""
    base = Path(base)
    avisos = []
    estado_gi = _estado_gitignore_raiz(base)
    if estado_gi["estado"] == "ausente":
        avisos.append(
            ".gitignore da raiz AUSENTE: sem ele o Git nao barra "
            "nada e senha/.env/backup/MANUAL SOBEM no git add -A "
            "(o tamanho do site neste resumo ja conta sem "
            "padroes, igual ao real). Restaure o .gitignore do "
            "pacote na raiz do projeto antes de enviar e confira "
            "com git status.")
    elif estado_gi["estado"] == "caixa":
        avisos.append(
            ".gitignore da raiz com caixa errada (%s): o Git no "
            "Linux/GitHub so le o nome exato .gitignore, entao "
            "senha/.env SOBEM no git add -A (tamanho neste "
            "resumo sem padroes, igual ao real). Renomeie %s "
            "para .gitignore (minusculo) antes de enviar."
            % (_nome_seguro(estado_gi["nome"]),
               _nome_seguro(estado_gi["nome"])))
    elif estado_gi["estado"] == "pasta":
        avisos.append(
            ".gitignore da raiz e uma PASTA, nao o arquivo de "
            "padroes: o Git nao barra nada e senha/.env SOBEM "
            "no git add -A. Apague a pasta .gitignore/ e "
            "restaure o arquivo .gitignore do pacote na raiz.")
    elif estado_gi["estado"] == "link":
        avisos.append(
            ".gitignore da raiz e um ATALHO/LINK, nao o arquivo: "
            "o Git nao le padrao de link e senha/.env SOBEM no "
            "git add -A (tamanho neste resumo sem padroes, igual "
            "ao real). Apague o link e copie o arquivo .gitignore "
            "do pacote de verdade na raiz.")
    elif estado_gi["estado"] == "ilegivel":
        avisos.append(
            ".gitignore da raiz ilegivel: confira se e o arquivo "
            "de padroes do pacote; sem ler, o tamanho neste "
            "resumo conta sem padroes e segredo pode subir.")
    elif estado_gi["estado"] == "ineficaz":
        sondas = estado_gi.get("sondas") or []
        exemplos = "; ".join(
            "%s (%s)" % (rel, resp) for rel, resp in sondas[:6])
        legitimos_sonda = set(_SONDAS_LEGITIMAS)
        sobe = [s for s in sondas
                if s[0] not in legitimos_sonda
                and s[0].removeprefix("musicas/")
                not in legitimos_sonda]
        barrado_leg = [s for s in sondas if s not in sobe]
        direcao = []
        if sobe:
            direcao.append(
                "nome de segredo que deveria barrar SOBE no "
                "git add -A (negacao posterior ou padrao "
                "inutil): " + "; ".join(
                    "%s (%s)" % s for s in sobe[:6]))
        if barrado_leg:
            direcao.append(
                "arquivo legitimo do app BARRADO e nao sobe "
                "(padrao largo demais): " + "; ".join(
                    "%s (%s)" % s for s in barrado_leg[:6]))
        avisos.append(
            ".gitignore da raiz INEFICAZ: %s%s. O tamanho "
            "neste resumo espelha o arquivo como esta "
            "(igual ao staged real). Apague a negacao/padrao "
            "nomeado ou restaure o .gitignore do pacote e "
            "confira com git status antes de enviar - segredo "
            "que ja subiu deve ser trocado/revogado."
            % (" | ".join(direcao),
               ("; e mais sonda(s) falhando (total %d)"
                % len(sondas)) if len(sondas) > 6 else ""))
        if estado_gi["faltando"]:
            avisos.append(
                ".gitignore da raiz tambem DIVERGENTE: faltam "
                "padroes essenciais (%s)."
                % ", ".join(estado_gi["faltando"][:8]))
    elif estado_gi["estado"] == "gigante":
        avisos.append(
            ".gitignore da raiz GIGANTE (acima do teto de "
            "leitura de 1 MB do Resumo): o Resumo leu so o "
            "comeco, NAO afirma que os padroes barram segredo "
            "(negacao depois do teto nao foi lida) e o tamanho "
            "pode divergir do staged real. Restaure o "
            ".gitignore enxuto do pacote e confira com "
            "git status antes de enviar.")
    elif estado_gi["estado"] == "divergente":
        avisos.append(
            ".gitignore da raiz DIVERGENTE do pacote: faltam "
            "padroes essenciais (%s). O tamanho neste resumo "
            "espelha o arquivo como esta, mas nome de segredo "
            "desses grupos pode SUBIR no git add -A. Restaure o "
            ".gitignore do pacote ou confira com git status "
            "antes de enviar."
            % ", ".join(estado_gi["faltando"][:8]))
    if estado_gi.get("texto"):
        avisos.extend(_avisos_linhas_negacao_estranhas(
            estado_gi["texto"]))
    # CNAME declarado (v3.1.2): so dominio proprio do Pages.
    for filho in sorted(base.iterdir(), key=lambda f: f.name) \
            if base.is_dir() else []:
        if filho.name.lower() == "cname" and filho.name != "CNAME":
            avisos.append(
                "%s na raiz: sobe mas NAO liga dominio proprio "
                "(so o CNAME exato, maiusculo, na raiz liga). "
                "Renomeie para CNAME se o dominio e seu, senao "
                "apague." % _nome_seguro(filho.name))
    cname = base / "CNAME"
    if _eh_link(cname):
        avisos.append(
            "CNAME na raiz e ATALHO/LINK: sobe como link e nao "
            "liga dominio proprio. Troque pelo arquivo CNAME de "
            "verdade com o seu dominio, ou apague.")
    elif cname.is_file():
        try:
            dominio = cname.read_text(
                encoding="utf-8", errors="replace").strip()[:80]
        except OSError:
            dominio = ""
        avisos.append(
            "CNAME na raiz (%s): sobe junto e liga dominio "
            "proprio no Pages. So mantenha se esse dominio e "
            "seu e esta configurado; senao apague o CNAME antes "
            "de publicar." % _nome_seguro(dominio or "vazio"))
    tocos = ("senha", "token", "segredo", "anotac", "anota\u00e7", "anotac\u0327",
             "password", "passwd", "passphrase", "secret",
             "credencia", "cred\u00eanc", "crede\u0302nc",
             "credential", "apikey",
             "api-key", "api_key", "api key", "chave",
             "confidencia", "confid\u00eanc", "confide\u0302nc",
             "autentica\u00e7",
             "autenticac", "autenticac\u0327",
             "private-key", "private_key", "private key",
             "privatekey", "backup")
    pastas_mp3 = set()
    arquivos_reais = []
    for raiz, dirs, arquivos in os.walk(base):
        rel_raiz = Path(raiz).relative_to(base)
        dirs[:] = [d for d in dirs if not _eh_link(Path(raiz) / d)
                   and d.lower() != ".git"
                   and not _tem_git_dentro(Path(raiz) / d)
                   and not (not rel_raiz.parts
                            and d.lower() == "backups")]
        for nome in sorted(arquivos):
            rel = (rel_raiz / nome).as_posix()
            arquivos_reais.append(rel)
            if rel_raiz.parts and nome.lower() == ".gitignore" \
                    and _caminho_barrado_gitignore(
                        rel_raiz.as_posix() + "/x"):
                avisos.append(
                    "%s aninhado dentro de pasta barrada (%s/): "
                    "o Git nem le esse aninhado nem stageia o "
                    "conteudo da pasta (pai excluido nao "
                    "re-inclui filho) - nada daqui sobe pelo "
                    "aninhado. Apague a pasta/aninhado se nao "
                    "precisa e confira com git status."
                    % (_nome_seguro(rel),
                       _nome_seguro(rel_raiz.as_posix())))
                continue
            if rel_raiz.parts and nome.lower() == ".gitignore":
                if nome != ".gitignore" or _eh_link(Path(raiz) / nome):
                    avisos.append(
                        "%s aninhado: nao sobe e o Git no Linux/"
                        "GitHub nao le esse nome/link, mas no "
                        "Windows pode confundir. Apague-o e "
                        "confira com git status antes de enviar."
                        % _nome_seguro(rel))
                    continue
                try:
                    texto_aninhado = _ler_texto_teto(
                        Path(raiz) / nome, 1_000_000)
                except OSError:
                    texto_aninhado = ""
                negacoes = [ln.strip() for ln in
                            texto_aninhado.splitlines()
                            if ln.startswith("!")]
                if negacoes:
                    avisos.append(
                        ".gitignore aninhado em %s COM negacao "
                        "(%s): presente no disco ele nega padroes "
                        "da raiz dentro desta pasta, arquivo de "
                        "segredo daqui ENTRA no git add -A "
                        "localmente e o proprio aninhado pode "
                        "subir junto. Apague-o e confira com git "
                        "status antes de enviar."
                        % (_nome_seguro(rel),
                           _nome_seguro(negacoes[0][:40])))
                else:
                    avisos.append(
                        ".gitignore aninhado em %s: ele nao sobe "
                        "(barrado pelo .gitignore da raiz) e sem "
                        "negacao nao libera segredo, mas padrao "
                        "local dele vale no git add -A desta "
                        "pasta. Apague-o para nao confundir e "
                        "confira com git status antes de enviar."
                        % _nome_seguro(rel))
            if nome.lower().endswith(".mp3"):
                partes = rel_raiz.parts
                for k in range(1, len(partes) + 1):
                    pastas_mp3.add("/".join(partes[:k]))
    texto_global, origem_global = _texto_exclude_global(base)
    if texto_global:
        avisos.append(
            "gitignore GLOBAL deste PC (%s) com padrao(oes) "
            "local(is): vale no git add -A aqui igual a "
            ".gitignore (precedencia menor; pode barrar "
            "legitimo ou liberar nome que a raiz nao cobre) "
            "e NAO sobe para o GitHub - outro PC nao tem "
            "essa regra. O tamanho neste resumo ja espelha "
            "o global. Confira/apague se nao foi voce."
            % _nome_seguro(origem_global))
    nojekyll = base / ".nojekyll"
    if nojekyll.is_dir() and not _eh_link(nojekyll):
        avisos.append(
            ".nojekyll e uma PASTA, nao o arquivo vazio que "
            "o GitHub Pages espera: apague a pasta e crie o "
            "arquivo .nojekyll vazio do pacote, senao o "
            "Pages pode processar/ignorar arquivo do app.")
    gitattrs = base / ".gitattributes"
    if gitattrs.is_file() and not _eh_link(gitattrs):
        try:
            texto_attrs = _ler_texto_teto(gitattrs, 262144)
        except OSError:
            texto_attrs = ""
        if re.search(r"(?m)^[^#\n]*\b(text|eol)\b", texto_attrs):
            avisos.append(
                ".gitattributes com regra text/eol: o Git pode "
                "gravar quebra de linha diferente no repositorio "
                "(CRLF/LF) e o tamanho staged pode divergir "
                "alguns bytes do tamanho neste resumo. Se nao "
                "foi voce, apague a regra text/eol do "
                ".gitattributes antes de enviar.")
    # Exclude + rastreados + legitimo barrado (v3.1.5).
    texto_exclude = _texto_info_exclude(base)
    linhas_exclude = [ln.strip() for ln in
                      texto_exclude.splitlines()
                      if ln.strip() and not ln.lstrip().startswith("#")]
    if linhas_exclude:
        avisos.append(
            ".git/info/exclude com %d padrao(oes) local(is) "
            "(%s%s): vale neste PC igual a .gitignore (pode "
            "barrar legitimo ou, com negacao, liberar nome "
            "que a raiz nao cobre) e NAO sobe para o GitHub "
            "- outro PC nao tem essa regra. O tamanho neste "
            "resumo ja espelha o exclude. Confira/apague se "
            "nao foi voce."
            % (len(linhas_exclude),
               ", ".join(_nome_seguro(_curto(ln, 60))
                         for ln in linhas_exclude[:6]),
               "; e mais %d" % (len(linhas_exclude) - 6)
               if len(linhas_exclude) > 6 else ""))
    rastreados, erro_rastreados = _rastreados_git(base)
    if erro_rastreados:
        avisos.append(
            "Nao consegui conferir arquivos ja rastreados "
            "(tracked) no Git: %s. Segredo ja commitado sobe "
            "mesmo barrado no .gitignore e o tamanho pode "
            "divergir do staged real; confira com git "
            "ls-files/git status antes de enviar."
            % erro_rastreados)
    elif rastreados:
        # So existente no disco: apagado, o add -A stageia a
        # remocao, nao o conteudo.
        # MANUAL/PASSO rastreado tem aviso proprio (rota
        # D) nomeando so o rastreado: fora daqui p/ nao
        # duplicar nem nomear o que nao esta rastreado.
        segredos_rastreados = sorted(
            rel for rel in rastreados
            if os.path.lexists(base / rel)
            and not re.match(
                r"(?i)(?:.*/)?(?:manua(?:l|is)s?|"
                r"passo[ _-]a[ _-]passo)(?:[^a-z].*)?"
                r"\.(?:txt|docx|doc)(?:\..*)?$",
                rel.rsplit("/", 1)[-1])
            and (_caminho_barrado_gitignore(rel)
                 or _nome_parece_segredo(rel)))
        if segredos_rastreados:
            avisos.append(
                "%d arquivo(s) JA RASTREADO(s) no Git com nome "
                "que o .gitignore barraria - rastreado SOBE no "
                "git add -A mesmo barrado, e o tamanho neste "
                "resumo ja conta o staged real: %s%s. Tire do "
                "indice com git rm --cached <arquivo> (mantem "
                "no PC), confira git status e, se e segredo "
                "que ja subiu, troque/revogue - apagar nao "
                "tira do historico."
                % (len(segredos_rastreados),
                   ", ".join(_nome_seguro(_curto(rel, 120))
                             for rel in segredos_rastreados[:6]),
                   "; e mais %d" % (len(segredos_rastreados) - 6)
                   if len(segredos_rastreados) > 6 else ""))
    # Legitimo do app barrado pelos padroes reais (fora das
    # sondas genericas): padrao especifico tipo slides/foto.png
    estado_leg = _estado_gitignore_raiz(base)
    padroes_leg = [("",) + pd for pd in
                   _padroes_gitignore(texto_exclude)]
    if estado_leg["texto"] is not None:
        padroes_leg += [("",) + pd for pd in
                        _padroes_gitignore(estado_leg["texto"])]
    if padroes_leg:
        legitimos_barrados = []
        for raiz_leg, dirs_leg, arquivos_leg in os.walk(base):
            rel_raiz_leg = Path(raiz_leg).relative_to(base)
            dirs_leg[:] = [d for d in dirs_leg
                           if not _eh_link(Path(raiz_leg) / d)
                           and d.lower() != ".git"
                           and not _tem_git_dentro(
                               Path(raiz_leg) / d)
                           and not (not rel_raiz_leg.parts
                                    and d.lower() == "backups")]
            for nome_leg in sorted(arquivos_leg):
                rel_leg = (rel_raiz_leg / nome_leg).as_posix()
                ext_leg = Path(nome_leg).suffix.lower()
                if ext_leg not in (".mp3", ".png", ".jpg",
                                   ".jpeg", ".webp", ".gif",
                                   ".ico", ".svg", ".css", ".js",
                                   ".html", ".webmanifest") \
                        and rel_leg not in (
                            "index.html", "manifest.webmanifest"):
                    continue
                if rel_leg in rastreados:
                    continue  # rastreado sobe, nao esta barrado
                if "_caminho_barrado_gitignore" in globals() \
                        and _caminho_barrado_gitignore(rel_leg):
                    continue  # barrado de proposito pelo pacote
                partes_leg = rel_leg.split("/")
                barrado_leg = _barrado_padroes(
                    padroes_leg, rel_leg, False) or any(
                    _barrado_padroes(
                        padroes_leg,
                        "/".join(partes_leg[:k]), True)
                    for k in range(1, len(partes_leg)))
                if barrado_leg:
                    legitimos_barrados.append(rel_leg)
        if legitimos_barrados:
            avisos.append(
                "%d arquivo(s) legitimo(s) do app BARRADO(s) "
                "pelos padroes atuais (.gitignore/exclude) - "
                "nao sobe(m) no git add -A e falta(m) no "
                "GitHub: %s%s. Apague o padrao que barra ou "
                "restaure o .gitignore do pacote e confira "
                "com git status."
                % (len(legitimos_barrados),
                   ", ".join(_nome_seguro(_curto(rel, 120))
                             for rel in legitimos_barrados[:6]),
                   "; e mais %d" % (len(legitimos_barrados) - 6)
                   if len(legitimos_barrados) > 6 else ""))
    # Nome REAL liberado (v3.2.0): sonda fixa nao conhece o
    # arquivo que esta no disco - negacao especifica
    # (!minhas-senhas-banco.txt, caixa alternada) ou padrao
    # do dono liberando pasta-midia (senhas.mp3/notas.txt,
    # barrado no .gitignore do pacote) deixa o real subir. Confere cada nome real com cara
    # de segredo contra os padroes reais e nomeia arquivo +
    # linha responsavel. Rastreado ja tem aviso proprio.
    if estado_gi.get("texto") is not None:
        padroes_reais = (
            [(n, pp, a, r, "gitignore global: " + ln)
             for n, pp, a, r, ln in _padroes_gitignore_com_linha(
                 _texto_exclude_global(base)[0])]
            + [(n, pp, a, r, "info/exclude: " + ln)
               for n, pp, a, r, ln in
               _padroes_gitignore_com_linha(texto_exclude)]
            + _padroes_gitignore_com_linha(estado_gi["texto"]))
        liberados_reais = []
        midia_segredo = []
        for rel_real in arquivos_reais:
            nome_real = rel_real.rsplit("/", 1)[-1]
            baixo_real = nome_real.lower()
            if rel_real not in rastreados and \
                    _nome_parece_segredo(rel_real):
                barrado_real, resp_real = _decisao_sonda(
                    padroes_reais, rel_real)
                if not barrado_real:
                    liberados_reais.append(
                        (rel_real, resp_real))
            elif baixo_real.endswith(_BARRADO_EXT_OK):
                # Midia com nome exato de segredo sobe POR
                # DESENHO (negacao de midia); promessa
                # qualificada: confira o conteudo, texto com
                # o mesmo nome continua barrado.
                haste = baixo_real.rsplit(".", 1)[0]
                if haste in ("senha", "senhas", "token",
                             "tokens", "segredo", "segredos",
                             "backup", "backups", "chave",
                             "chaves", "password", "secret",
                             "credencial", "credenciais",
                             "confidencial", "confidenciais"):
                    barrado_midia, _resp_m = _decisao_sonda(
                        padroes_reais, rel_real)
                    if not barrado_midia:
                        midia_segredo.append(rel_real)
        if liberados_reais:
            avisos.append(
                "%d arquivo(s) REAL(is) com nome de segredo/"
                "manual LIBERADO(s) pelos padroes atuais - "
                "SOBE(m) no git add -A: %s%s. Apague a "
                "negacao nomeada, renomeie o arquivo ou "
                "restaure o .gitignore do pacote e confira "
                "com git status antes de enviar."
                % (len(liberados_reais),
                   "; ".join(
                       "%s (%s)" % (
                           _nome_seguro(_curto(rel, 120)),
                           ("linha %r" % resp) if resp
                           else "nenhum padrao barra")
                       for rel, resp in liberados_reais[:6]),
                   "; e mais %d" % (len(liberados_reais) - 6)
                   if len(liberados_reais) > 6 else ""))
        if midia_segredo:
            avisos.append(
                "%d arquivo(s) de MIDIA com nome exato de "
                "segredo sobe(m) POR DESENHO (a negacao de "
                "midia do .gitignore devolve audio/imagem; "
                "texto com o mesmo nome continua barrado): "
                "%s%s. Confira de ouvido/olho se e audio/"
                "imagem mesmo - se for texto disfarcado ou "
                "captura de segredo, renomeie/apague antes "
                "de enviar."
                % (len(midia_segredo),
                   ", ".join(_nome_seguro(_curto(rel, 120))
                             for rel in midia_segredo[:6]),
                   "; e mais %d" % (len(midia_segredo) - 6)
                   if len(midia_segredo) > 6 else ""))
    # MANUAL/PASSO rastreado (rota D, v3.2.0): repo existente
    # clonado com manual ja commitado - rastreado sobe no
    # repo publico mesmo barrado no .gitignore, inclusive
    # se o arquivo sumiu do disco mas continua no indice.
    manuais_rastreados = sorted(
        rel for rel in rastreados
        if re.match(r"(?i)(?:.*/)?(?:manua(?:l|is)s?|"
                    r"passo[ _-]a[ _-]passo)(?:[^a-z].*)?"
                    r"\.(?:txt|docx|doc)(?:\..*)?$",
                    rel.rsplit("/", 1)[-1]))
    if manuais_rastreados:
        # Nomeia SO o(s) rastreado(s) e o comando exato
        # so com ele(s) (v3.2.1): um so rastreado nao
        # manda apagar o outro do indice.
        comando_rm = "git rm --cached -- " + " ".join(
            '"%s"' % rel.replace('"', "'")
            for rel in manuais_rastreados[:20])
        avisos.append(
            "%s JA RASTREADO(s) no Git (rota D - repo "
            "existente): %s%s. Rastreado SOBE para o "
            "repositorio publico no git add -A/push mesmo "
            "barrado no .gitignore. Tire do indice com "
            "%s (mantem no PC), commite a remocao e "
            "confira git status; o que ja subiu continua "
            "no historico."
            % ("MANUAL/PASSO_A_PASSO"
               if {"MANUAL.txt", "PASSO_A_PASSO.txt"}
               <= {rel.rsplit("/", 1)[-1]
                   for rel in manuais_rastreados}
               else ", ".join(manuais_rastreados[:6]),
               ", ".join(_nome_seguro(_curto(rel, 120))
                         for rel in manuais_rastreados[:6]),
               "; e mais %d" % (len(manuais_rastreados) - 6)
               if len(manuais_rastreados) > 6 else "",
               comando_rm))
    for pasta in sorted(pastas_mp3):
        nome = pasta.rsplit("/", 1)[-1].lower()
        if any(toco in nome for toco in tocos) or nome in (
                ".aws", ".ssh", "__pycache__", ".gitignore",
                ".github", ".gitmodules") or re.search(
                r"auth(?:[0-9]|s(?:[0-9]|[^a-z]|$)|[^a-z]|$)", nome) \
                or re.search(
                r"env(?:[0-9]|s(?:[0-9]|[^a-z]|$)|[^a-z]|$)", nome):
            avisos.append(
                "Pasta '%s' tem palavra barrada no nome e MP3 "
                "dentro: o .gitignore barra a pasta inteira de "
                "subir ao GitHub (a musica nao chega la). Renomeie "
                "a pasta sem senha/token/segredo/chave/"
                "confidencial/backup/auth no nome." % _nome_seguro(pasta))
    return avisos


def _arquivos_grandes(base):
    """(lista [(rel, tamanho)] >100 MB, maior (rel, tamanho)).

    Qualquer lugar do projeto - raiz, logo/, icons/, slides/,
    pastas de audio e ate backups/ (que nao vai para o GitHub, mas
    o aviso nomeia onde esta). So o interior de .git/ fica fora
    (interno do Git). Link nao conta pelo tamanho do alvo.
    """
    base = Path(base)
    grandes = []
    maior = ("", 0)
    for raiz, dirs, arquivos in os.walk(base):
        rel_raiz = Path(raiz).relative_to(base)
        dirs[:] = [d for d in dirs
                   if not _eh_link(Path(raiz) / d)
                   and d.lower() != ".git"
                   and not _tem_git_dentro(Path(raiz) / d)]
        for nome in arquivos:
            caminho = Path(raiz) / nome
            if _eh_link(caminho):
                continue
            try:
                tamanho = caminho.stat().st_size
            except OSError:
                continue
            rel = _nome_seguro((rel_raiz / nome).as_posix())
            if tamanho > maior[1]:
                maior = (rel, tamanho)
            if tamanho > LIMITE_ARQUIVO_GITHUB:
                grandes.append((rel, tamanho))
    grandes.sort(key=lambda item: -item[1])
    return grandes, maior


def _variantes_reais(base, canonica):
    """Pastas reais iguais a canonica sem diferenciar caixa.

    Linux/Actions: Comerciais/ e comerciais/ sao pastas distintas;
    as duas sao a categoria conhecida e MESCLAM (nunca metade em
    silencio). Exata primeiro, depois as outras em ordem estavel.
    No Windows colapsa para uma (normcase), comportamento atual.
    Link entra na lista (quem le filtra e o aviso nomeia)."""
    if len(str(canonica)) > 1024:
        return []
    niveis = [(Path(base), ())]
    for parte in canonica.split("/"):
        proximos = []
        for atual, partes in niveis:
            try:
                filhos = [f for f in atual.iterdir() if f.is_dir()]
            except OSError:
                continue
            exatos = sorted((f for f in filhos if f.name == parte),
                            key=lambda f: f.name)
            outros = sorted(
                (f for f in filhos
                 if f.name != parte and f.name.lower() == parte.lower()),
                key=lambda f: f.name.lower())
            for filho in exatos + outros:
                proximos.append((filho, partes + (filho.name,)))
        niveis = proximos
        if not niveis:
            break
    saida, vistos = [], set()
    for caminho, _partes in niveis:
        chave = os.path.normcase(str(caminho))
        if chave not in vistos:
            vistos.add(chave)
            saida.append(caminho)
    return saida


def _rel_real(base, caminho):
    try:
        return Path(caminho).relative_to(Path(base)).as_posix()
    except ValueError:
        return str(caminho)


def varrer(base, progresso=None, cancelar=None):
    """Le as pastas e devolve (grade, resumo). NAO grava nada.

    cancelar: funcao sem argumentos; se devolver True, levanta
    OperacaoCancelada (a janela continua responsiva e nada grava).
    Link/junction e subpasta proibida aninhada ficam fora da grade
    com aviso nomeando; LEIA-ME-*.mp3 e audio e entra (toca).
    """
    base = Path(base)
    grade = {"musicas": {p: [] for p in PASTAS_MUSICAS},
             "vinhetas": [], "comerciais": [],
             "horaCerta": {"sinal": None, "horas": {}, "minutos": {},
                           "outros": []},
             "slides": [], "pastas": {}, "arquivos": {}}
    resumo = {"contagens": {}, "duracoes": {}, "tamanhos": {},
              "avisos": [], "invalidos": [],
              "metodos": {"proprio": 0, "ffprobe": 0,
                          "conferidos_ffprobe": 0, "divergentes": 0},
              "ffprobe_disponivel": shutil.which("ffprobe") is not None,
              "exemplos": 0, "maior_arquivo": ("", 0),
              "_cauda_tag": 0, "_hora_outros": [],
              "_hora_mp3_sinal": False, "_sinal_legado": False,
              "_sinal_candidatos": [], "_hora_subpasta": [],
              "hora_cobertura": "", "insercoes": [],
              "_caixa_divergente": [], "_hhmm_colisao": [],
              "_nomes_invalidos": [], "_nomes_invalidos_total": 0}
    # Categorias conhecidas SEM diferenciar caixa (v3.0.4):
    # Comerciais/, Vinhetas/Padrao/, Hora-Certa/, MUSICAS/MANHA/
    # renomeadas no GitHub nao morrem no runner Linux. Nome da
    # categoria e canonico; o arquivo na grade guarda o caminho
    # REAL (caixa real = URL certa no GitHub). Duas caixas
    # coexistindo mesclam, com aviso (checkout Windows colide).
    canonicas = (["musicas/" + p for p in PASTAS_MUSICAS]
                 + ["vinhetas", "comerciais", "hora-certa", "slides"])
    categorias = []  # [(nome_canonico_ou_real, pasta_real)]
    for nome in canonicas:
        variantes = _variantes_reais(base, nome)
        if not variantes:
            categorias.append((nome, base / nome))
        for pasta_real in variantes:
            categorias.append((nome, pasta_real))
            rel_real = _rel_real(base, pasta_real)
            if rel_real != nome:
                resumo["_caixa_divergente"].append((rel_real, nome))
    # Pastas novas criadas pelo usuario (qualquer pasta com MP3 nela ou
    # nas subpastas, ex.: louvores/, musicas/gospel/, musicas/ inteira):
    # entram em grade.pastas (pool recursivo) para os eventos poderem
    # tocar nelas. Fora: backups/.git/.github e as pastas que nao sao
    # audio da programacao (comparacao sem caixa). Grupo de caixas
    # colididas (vinhetas/padrao x Vinhetas/Padrao) mescla numa chave.
    conhecidas_lower = {nome.lower() for nome in canonicas}
    grupos = {}
    for rel_pasta in sorted(_pastas_com_mp3(base)):
        if (rel_pasta.split("/")[0].lower() in PASTAS_PROIBIDAS_PASSO
                or rel_pasta.lower() in conhecidas_lower):
            continue
        grupos.setdefault(rel_pasta.lower(), []).append(rel_pasta)
    for lower in sorted(grupos):
        variantes = sorted(grupos[lower],
                           key=lambda r: (r != lower, r.lower()))
        nome = lower if len(variantes) > 1 else variantes[0]
        if len(variantes) > 1:
            for rel_real in variantes:
                if rel_real != nome:
                    resumo["_caixa_divergente"].append(
                        (rel_real, nome))
        for rel_real in variantes:
            categorias.append((nome, base / rel_real))
    categorias.append(("raiz", base))  # MP3 solto na raiz: arquivo especifico
    listas = [_arquivos(pasta, base=base) for _nome, pasta in categorias]
    # Raiz em QUALQUER caixa (.mp3/.MP3/.Mp3/.mP3): glob("*.mp3")
    # e sensivel a caixa no Linux (runner do Actions) e deixava
    # RAIZ.MP3 fora, divergindo do Windows (v3.0.2).
    listas[-1] = sorted(
        (f for f in base.iterdir()
         if f.is_file() and f.suffix.lower() == ".mp3"
         and not _tem_surrogate(f.name)
         and not _eh_link(f)),
        key=lambda f: f.name.lower())
    # Nome com bytes invalidos (v3.1.1): fora da grade em
    # qualquer pasta/nivel, aviso agregado nomeando no Resumo;
    # gerar/Resumo concluem sem traceback e sem caminho quebrado.
    (resumo["_nomes_invalidos_total"],
     resumo["_nomes_invalidos"]) = _nomes_invalidos(base)
    resumo["avisos"].extend(_avisos_links_e_proibidas(base))
    resumo["avisos"].extend(_avisos_gitignore_e_segredo(base))
    resumo["avisos"].extend(_avisos_workflow(base))
    total = sum(len(v) for v in listas)
    feitos = 0
    # Pools se sobrepoem (musicas/ contem musicas/manha/): o mesmo
    # arquivo entra em mais de um pool, mas duracao/tamanho/metodo/
    # invalido/exemplo contam UMA vez nos totais do resumo.
    leituras = {}
    vistos = set()
    audio_unico = {}  # rel -> (duracao, tamanho)
    hashes = {}  # sha256 -> [rel] (duplicados exatos)

    for (nome, pasta), lista_pasta in zip(categorias, listas):
        nome_lower = nome.lower()
        contagem = duracao_total = tamanho_total = 0
        for caminho in lista_pasta:
            feitos += 1
            if cancelar is not None and cancelar():
                raise OperacaoCancelada(
                    "Operacao cancelada pelo usuario; nada foi gravado.")
            rel_bruto = caminho.relative_to(base).as_posix()
            if _tem_surrogate(rel_bruto):
                continue  # nome invalido: fora, aviso agregado
            if progresso:
                progresso(feitos, total, rel_bruto)
            if _eh_leia_me_nao_audio(caminho.name) or (
                    nome == "slides"
                    and caminho.name.upper().startswith("LEIA-ME")):
                continue
            rel = caminho.relative_to(base).as_posix()
            tamanho = caminho.stat().st_size
            primeira_vez = rel not in vistos
            vistos.add(rel)
            if primeira_vez and "exemplo" in caminho.name.lower():
                resumo["exemplos"] += 1
            if nome_lower == "slides":
                if caminho.suffix.lower() in EXT_SLIDES:
                    grade["slides"].append({"arquivo": rel, "titulo": titulo_de(caminho.name)})
                    contagem += 1
                    tamanho_total += tamanho
                elif primeira_vez:
                    resumo["avisos"].append("Ignorado em slides/ (use PNG/JPG/WEBP/GIF): " + rel)
                continue
            if caminho.suffix.lower() != ".mp3":
                if primeira_vez and caminho.suffix.lower() in EXT_AUDIO_IGNORADO:
                    resumo["avisos"].append(
                        "Ignorado (converta para MP3 96-128 kbps; "
                        "hora-certa 64-96 mono): " + rel)
                continue
            if rel not in leituras:
                def _progresso_arquivo(posicao, tamanho_total,
                                       _feitos=feitos, _rel=rel):
                    # Progresso DENTRO do arquivo (MP3 gigante/
                    # segmentado): barra anda em fracao e o status
                    # mostra o % do arquivo, nao congela no passo.
                    if progresso and tamanho_total:
                        fracao = posicao / tamanho_total
                        progresso(_feitos - 1 + fracao, total,
                                  "%s (%d%% do arquivo)"
                                  % (_rel, round(fracao * 100)))
                leituras[rel] = duracao_mp3(
                    caminho, cancelar=cancelar,
                    progresso_arquivo=_progresso_arquivo)
            leitura = leituras[rel]
            dur = leitura["duracao"]
            if primeira_vez:
                for aviso in leitura["avisos"]:
                    if "byte(s) apos o ultimo frame" in aviso:
                        # Cauda/tag ID3: agrega (798 avisos iguais
                        # escondiam o aviso importante na v2.0).
                        resumo["_cauda_tag"] += 1
                    else:
                        resumo["avisos"].append(rel + ": " + aviso)
                if leitura["conferido_ffprobe"]:
                    resumo["metodos"]["conferidos_ffprobe"] += 1
                if leitura["divergente"]:
                    resumo["metodos"]["divergentes"] += 1
            if not dur:
                if primeira_vez:
                    resumo["invalidos"].append(rel)
                continue
            if primeira_vez:
                resumo["metodos"][leitura["metodo"]] += 1
                audio_unico[rel] = (dur, tamanho)
                try:
                    h = hashlib.sha256()
                    with open(caminho, "rb") as fh:
                        for bloco_bytes in iter(lambda: fh.read(262144), b""):
                            h.update(bloco_bytes)
                    hashes.setdefault(h.hexdigest(), []).append(rel)
                except OSError:
                    pass
            # pasta do item = onde o arquivo mora (estavel entre pools
            # que se sobrepoem): musicas/gospel/x.mp3 -> "gospel".
            pai = rel.rsplit("/", 1)[0] if "/" in rel else "raiz"
            if pai.lower().startswith("musicas/") \
                    and "/" not in pai[8:]:
                seg = pai.split("/", 1)[1]
                pasta_item = (seg.lower() if seg.lower() in PASTAS_MUSICAS
                              else seg)
            else:
                pasta_item = pai
            item = {"arquivo": rel, "titulo": titulo_de(caminho.name),
                    "duracao": round(dur, 3), "pasta": pasta_item}
            grade["arquivos"][rel] = item
            if nome_lower not in ("hora-certa", "raiz"):
                grade["pastas"].setdefault(nome, []).append(item)
            if nome_lower.startswith("musicas/") \
                    and "/" not in nome_lower[8:]:
                # Periodo conhecido OU pasta nova (musicas/gospel),
                # em qualquer caixa: chave canonica minuscula.
                pasta_musica = nome_lower.split("/", 1)[1]
                grade["musicas"].setdefault(pasta_musica, []).append(item)
            elif nome_lower == "vinhetas":
                # v3.0: rotacao automatica so direto + padrao/**.
                # Outras subpastas ficam em grade.pastas (evento/
                # insercao), fora da rotacao.
                resto = rel.split("/", 1)[1] if "/" in rel else ""
                if "/" not in resto or resto.lower().startswith("padrao/"):
                    grade["vinhetas"].append(item)
            elif nome_lower == "comerciais":
                grade["comerciais"].append(item)
            elif nome_lower == "hora-certa":
                stem = caminho.stem.lower()
                m = re.match(r"^hora[-_ ]?([0-9]{1,2})$", stem)
                m_hhmm = re.match(r"^([01][0-9]|2[0-3])([0-5][0-9])$", stem)
                # v3.0.1: so arquivo DIRETO em hora-certa/ vale como
                # sinal/HHMM/legado. Subpasta nao sobrescreve a raiz
                # em silencio: vai para "outros" com aviso nomeando.
                direto = "/" not in rel.split("/", 1)[1]
                precedencia_sinal = {"sinal": 0, "sinal-hora": 1,
                                     "sinal_hora": 2, "hora": 3}
                if not direto:
                    grade["horaCerta"]["outros"].append(item)
                    if primeira_vez:
                        resumo["_hora_subpasta"].append(rel)
                elif stem in precedencia_sinal:
                    # Candidatos coletados; vence a precedencia
                    # sinal > sinal-hora > sinal_hora > hora (este
                    # ultimo COM aviso, conferir de ouvido). Varios
                    # candidatos geram aviso nomeando todos.
                    if primeira_vez:
                        resumo["_sinal_candidatos"].append(
                            (precedencia_sinal[stem], rel, item))
                elif m_hhmm:
                    existente = grade["horaCerta"]["minutos"].get(stem)
                    if existente and existente["arquivo"] != rel:
                        # Duas caixas de hora-certa/ com o mesmo HHMM:
                        # vale a primeira (caixa exata primeiro),
                        # nomeando as duas - nunca sobrescreve calado.
                        if primeira_vez:
                            resumo["_hhmm_colisao"].append(
                                (stem, existente["arquivo"], rel))
                    else:
                        grade["horaCerta"]["minutos"][stem] = item
                elif m and 0 <= int(m.group(1)) <= 23:
                    chave_h = "%02d" % int(m.group(1))
                    existente = grade["horaCerta"]["horas"].get(chave_h)
                    if existente and existente["arquivo"] != rel:
                        if primeira_vez:
                            resumo["_hhmm_colisao"].append(
                                (chave_h, existente["arquivo"], rel))
                    else:
                        grade["horaCerta"]["horas"][chave_h] = item
                else:
                    grade["horaCerta"]["outros"].append(item)
                    if primeira_vez:
                        resumo["_hora_outros"].append(rel)
            contagem += 1
            duracao_total += dur
            tamanho_total += tamanho
        resumo["contagens"][nome] = \
            resumo["contagens"].get(nome, 0) + contagem
        resumo["duracoes"][nome] = \
            resumo["duracoes"].get(nome, 0) + duracao_total
        resumo["tamanhos"][nome] = \
            resumo["tamanhos"].get(nome, 0) + tamanho_total

    if resumo["_sinal_candidatos"]:
        candidatos = sorted(resumo["_sinal_candidatos"],
                            key=lambda c: (c[0], c[1].lower()))
        resumo["_sinal_candidatos"] = [c[1] for c in candidatos]
        grade["horaCerta"]["sinal"] = candidatos[0][2]
        resumo["_sinal_legado"] = candidatos[0][0] < 3
        resumo["_hora_mp3_sinal"] = any(
            c[1].rsplit("/", 1)[-1].lower() == "hora.mp3"
            for c in candidatos)
        resumo["_hora_mp3_rel"] = next(
            (c[1] for c in candidatos
             if c[1].rsplit("/", 1)[-1].lower() == "hora.mp3"), "")
    resumo["total_tamanho"] = _tamanho_site(base)
    # >100 MB em QUALQUER lugar do projeto (raiz, logo/, backups/
    # inclusive; so .git/ interno fica fora), nao so nas pastas
    # varridas para a grade.
    grandes, maior = _arquivos_grandes(base)
    resumo["arquivos_grandes"] = grandes
    resumo["maior_arquivo"] = maior
    # Totais unicos (pool pai/filho nao dobra): duracao e bytes de audio.
    resumo["total_duracao"] = sum(d for d, _t in audio_unico.values())
    resumo["audio_bytes"] = sum(t for _d, t in audio_unico.values())
    # Musica valida = audio fora de vinhetas/comerciais/hora-certa,
    # incluindo pasta nova (musicas/gospel, louvores) e MP3 na raiz.
    resumo["total_musicas"] = sum(
        1 for rel in audio_unico
        if rel.split("/")[0].lower() not in
        ("vinhetas", "comerciais", "hora-certa"))
    resumo["_duplicados"] = [sorted(v) for v in hashes.values()
                              if len(v) > 1]
    resumo["hora_cobertura"] = _cobertura_hora(grade)
    resumo["insercoes"], avisos_ins = _insercoes_config(base, grade)
    resumo["avisos"].extend(avisos_ins)
    resumo["fuso_radio"], avisos_fuso = _fuso_radio_config(base)
    resumo["avisos"].extend(avisos_fuso)
    resumo["config_v320"], avisos_v320 = _resumo_config_v320(
        base, grade)
    resumo["avisos"].extend(avisos_v320)
    resumo["avisos"].extend(_avisos_grade_nao_sobe(base, grade))
    _avisos_gerais(base, grade, resumo)
    return grade, resumo


def _cobertura_hora(grade):
    """Texto preciso de cobertura HHMM: completas, faltas, ausentes."""
    minutos = grade.get("horaCerta", {}).get("minutos", {})
    if not minutos:
        horas = grade.get("horaCerta", {}).get("horas", {})
        return ("sem HHMM; legado hora-00..23: %d arquivo(s)" % len(horas)
                if horas else "sem HHMM nem legado")
    chaves = set(minutos)
    completas, incompletas, ausentes = [], [], []
    for h in range(24):
        hh = "%02d" % h
        presentes = sum(1 for m in range(60)
                        if "%s%02d" % (hh, m) in chaves)
        if presentes == 60:
            completas.append(hh)
        elif presentes:
            incompletas.append("%s (%d/60, faltam %d)"
                               % (hh, presentes, 60 - presentes))
        else:
            ausentes.append(hh)
    partes = ["%d arquivo(s) HHMM" % len(chaves)]
    if completas:
        partes.append("hora(s) completa(s): " + ", ".join(completas))
    if incompletas:
        partes.append("incompleta(s): " + ", ".join(incompletas))
    if ausentes:
        partes.append("sem arquivo: " + ", ".join(ausentes))
        tarde = [h for h in ausentes if int(h) >= 13]
        if tarde:
            partes.append(
                "tarde/noite sem arquivo usa mapeamento relogio 12h "
                "(13:05 toca 0105) quando o arquivo 12h existe")
    return "; ".join(partes)

# --- Parser de literal JS do config (v3.0.6) -----------------------
# Le insercoesAutomaticas igual ao app/motor sem EXECUTAR codigo,
# mas SO afirma se o arquivo inteiro for a forma esperada:
# ("use strict";)? (window.|self.|globalThis.|this.|var)?
# RADIO_CONFIG = { objeto literal puro }; e nada mais. Qualquer
# codigo fora do literal (mutacao posterior, push/delete/assign,
# alias, let/const, funcao/if mesmo nao executados, eval) ou
# sintaxe invalida (@@@, truncado, octal, escape incompleto)
# vira "nao consegui ler com certeza - vale o que o app mostra",
# nunca regra errada confiante. FAIL-CLOSED TOTAL (v3.0.5):
# expressao/template com interpolacao/regex (qualquer uma, sem
# afirmar validacao semantica)/shorthand/spread/computada/
# getter/__proto__/IIFE em QUALQUER ocorrencia, mesmo
# sobrescrita por chave duplicada depois, derruba para incerteza
# - duplicada pura vale a ultima, duplicada nao lava incerteza.
# Template sem interpolacao e texto; template nao e chave.
# Tokenizer estrito igual ao JS: identificador/keyword escapada,
# ASI sem ; na mesma linha, numero 0x_8/0b_1000/0_1, U+2028/
# U+2029 encerram comentario //, BOM e whitespace valido;
# string/template decodificam par de surrogates e continuacao
# U+2028/U+2029 igual ao JS (surrogate solto = incerteza);
# comentario HTML <!-- / --> no inicio da linha, diretivas
# repetidas no prologo e octal legado sloppy sao lidos igual
# ao navegador (octal com "use strict" = incerteza).

class _JSIncerto:
    def __repr__(self):
        return "<expressao JS nao literal>"


class _JSObjeto(dict):
    """Objeto literal com chaves incertas (spread/computada/getter)."""
    def __init__(self):
        super().__init__()
        self.incertos = set()
        self.spread = False
        self.resolvidos = set()
        self.proto = False       # chave __proto__ (mexe no prototipo)
        self.nao_literal = False  # getter/setter/metodo


class _JSBuraco:
    """Buraco em lista [, {..}]: motor/app pulam (forEach)."""
    def __repr__(self):
        return "<buraco>"


class _JSUndefined:
    def __repr__(self):
        return "undefined"


class _JSPuro:
    """Literal inerte validado (regex / template so de literais)."""
    def __repr__(self):
        return "<literal inerte>"


class _JSErro(Exception):
    pass


class _JSTetoErro(_JSErro):
    """Teto do parser do Resumo excedido (v3.1.0): a mensagem e o
    aviso de incerteza nomeando o teto - nunca regra afirmada."""


class _JSStr(str):
    """String com marca de grafia exata 'use strict' (diretiva)."""
    exata_use_strict = False


class _JSTokens(list):
    """Tokens + flags (octal legado, ide/incerto em algum lugar)."""
    legado_octal = False
    tem_ide = False
    tem_incerto = False


_RE_SURROGATE = re.compile("[\ud800-\udfff]")


def _js_juntar_surrogates(valor):
    """Junta par de surrogates igual ao JS (\\ud83d\\ude00 = emoji).

    Surrogate solto (\\ud83d sem par, \\u{d83d}) nao tem caminho
    de arquivo equivalente: _JSErro = Resumo declara incerteza,
    nunca diagnostico confiante errado nem quebra ao imprimir."""
    if not _RE_SURROGATE.search(valor):
        return valor
    saida = []
    i = 0
    while i < len(valor):
        codigo = ord(valor[i])
        if 0xD800 <= codigo <= 0xDBFF:
            if i + 1 < len(valor) and \
                    0xDC00 <= ord(valor[i + 1]) <= 0xDFFF:
                saida.append(chr(0x10000 + ((codigo - 0xD800) << 10)
                                 + (ord(valor[i + 1]) - 0xDC00)))
                i += 2
                continue
            raise _JSErro("surrogate solto em string")
        if 0xDC00 <= codigo <= 0xDFFF:
            raise _JSErro("surrogate solto em string")
        saida.append(valor[i])
        i += 1
    return "".join(saida)


def _js_escape(texto, i, contexto="string"):
    """Escape apos a barra em texto[i]=='\\\\'. (char, novo_i, legado).

    Igual ao JS (v3.0.6): continuacao de linha com \\ + LF/CR/
    CRLF/U+2028/U+2029 some; \\x 2 hex, \\u 4 hex ou \\u{...}
    ate U+10FFFF; octal legado em string (\\143 = 'c', \\8 = '8')
    decodifica como o navegador em modo sloppy e marca legado=True
    (com diretiva "use strict" no arquivo isso e SyntaxError no
    navegador: quem chama derruba para incerteza). Em template
    octal/\\8/\\9 e erro sempre, igual ao JS. Escape incompleto
    levanta _JSErro."""
    n = texto[i + 1] if i + 1 < len(texto) else ""
    if not n:
        raise _JSErro("escape incompleto no fim")
    simples = {"n": "\n", "t": "\t", "r": "\r", "b": "\b",
               "f": "\f", "v": "\v"}
    if n in simples:
        return simples[n], i + 2, False
    if n in "0123456789":
        if contexto == "template":
            if n == "0" and not texto[i + 2:i + 3].isdigit():
                return "\0", i + 2, False
            raise _JSErro("escape octal em template")
        if n == "0" and not texto[i + 2:i + 3].isdigit():
            return "\0", i + 2, False
        if n in "89":
            return n, i + 2, True
        # LegacyOctalEscapeSequence: 0-3 ate 3 digitos, 4-7 ate 2;
        # \\08 = NUL + '8' (so o 0 entra), \\0128 = LF + '8'.
        if n == "0" and texto[i + 2:i + 3] in ("8", "9"):
            return "\0", i + 2, True
        maximo = 3 if n in "0123" else 2
        j = i + 1
        while j < len(texto) and j < i + 1 + maximo \
                and texto[j] in "01234567":
            j += 1
        return chr(int(texto[i + 1:j], 8)), j, True
    if n == "x":
        trecho = texto[i + 2:i + 4]
        if not re.fullmatch(r"[0-9a-fA-F]{2}", trecho or ""):
            raise _JSErro("escape \\x incompleto")
        return chr(int(trecho, 16)), i + 4, False
    if n == "u":
        if texto[i + 2:i + 3] == "{":
            # Janela limitada: find ate o fim do texto a cada
            # escape era quadratico; \u{ com mais de 1024 hex
            # (zeros a esquerda) vira incerteza, nao afirmacao.
            j = texto.find("}", i + 3, i + 3 + 1024)
            trecho = texto[i + 3:j] if j > 0 else ""
            if j <= 0 or not re.fullmatch(r"[0-9a-fA-F]+", trecho or ""):
                raise _JSErro("escape \\u{...} invalido")
            codigo = int(trecho, 16)
            if codigo > 0x10FFFF:
                raise _JSErro("escape \\u{...} fora do Unicode")
            return chr(codigo), j + 1, False
        trecho = texto[i + 2:i + 6]
        if not re.fullmatch(r"[0-9a-fA-F]{4}", trecho or ""):
            raise _JSErro("escape \\u incompleto")
        return chr(int(trecho, 16)), i + 6, False
    if n in ("\n", "\r", "\u2028", "\u2029"):
        j = i + 2
        if n == "\r" and texto[j:j + 1] == "\n":
            j += 1
        return "", j, False
    return n, i + 2, False


_RE_STR_ASPAS = {"'": re.compile(r"['\\\n\r]"),
                 '"': re.compile(r'["\\\n\r]')}


def _js_string(texto, i):
    """(valor, novo_i, legado, exata_use_strict).

    Trecho comum em bloco (regex em C ate aspa/barra/quebra):
    string gigante nao varre caractere a caractere em Python."""
    aspa = texto[i]
    inicio = i
    i += 1
    saida = []
    legado = False
    padrao = _RE_STR_ASPAS[aspa]
    while True:
        m = padrao.search(texto, i)
        if m is None:
            raise _JSErro("string nao fechada")
        if m.start() > i:
            saida.append(texto[i:m.start()])  # U+2028/29 crus valem
        c = texto[m.start()]
        if c == aspa:
            fim = m.start() + 1
            exata = (fim - inicio == 12
                     and texto[inicio:fim] in ('"use strict"',
                                               "'use strict'"))
            return (_js_juntar_surrogates("".join(saida)), fim,
                    legado, exata)
        if c in ("\n", "\r"):
            raise _JSErro("string nao fechada")
        ch, i, leg = _js_escape(texto, m.start(), "string")
        legado = legado or leg
        saida.append(ch)


_RE_TEMPLATE = re.compile(r"[`\\$\r]")


def _js_template(texto, i):
    """Template: (valor, novo_i, pura, legado). valor None se tem
    ${}; pura=False se a interpolacao usa identificador/chamada/
    etc (pode lancar/mutar: Resumo nao afirma). Quebra de linha
    crua CR/CRLF vira LF igual ao JS; U+2028/U+2029 crus ficam.
    Trecho comum em bloco (regex em C)."""
    i += 1
    saida = []
    tem_expr = False
    pura = True
    legado = False
    while True:
        m = _RE_TEMPLATE.search(texto, i)
        if m is None:
            raise _JSErro("template nao fechado")
        if m.start() > i:
            saida.append(texto[i:m.start()])
        i = m.start()
        c = texto[i]
        if c == "`":
            valor = _js_juntar_surrogates("".join(saida))
            return (None if tem_expr else valor), i + 1, pura, legado
        if c == "\\":
            ch, i, leg = _js_escape(texto, i, "template")
            legado = legado or leg
            saida.append(ch)
            continue
        if c == "$":
            if texto[i + 1:i + 2] == "{":
                tem_expr = True
                i, expr_pura, leg = _js_pular_interpolacao(texto, i + 2)
                pura = pura and expr_pura
                legado = legado or leg
            else:
                saida.append("$")
                i += 1
            continue
        # c == "\r": CR/CRLF cru vira LF
        saida.append("\n")
        i += 2 if texto[i + 1:i + 2] == "\n" else 1


_RE_QUEBRA = re.compile("[\n\r\u2028\u2029]")


def _js_fim_comentario_linha(texto, i):
    m = _RE_QUEBRA.search(texto, i)
    return m.start() if m else len(texto)


def _js_pular_interpolacao(texto, i):
    """Pula ${...}: (novo_i, pura, legado). Pura = so literais/
    operadores; identificador (fora true/false/null/undefined/
    Infinity/NaN), objeto/array com chave ou chamada torna
    nao-pura. Comentario HTML <!-- vale; --> so no inicio da
    linha logica, igual ao JS em script classico."""
    nivel = 1
    pura = True
    legado = False
    inicio_linha = False
    while i < len(texto):
        c = texto[i]
        if c in ("'", '"'):
            _v, i, leg, _e = _js_string(texto, i)
            legado = legado or leg
            inicio_linha = False
            continue
        if c == "`":
            _v, i, tpl_pura, leg = _js_template(texto, i)
            pura = pura and tpl_pura
            legado = legado or leg
            inicio_linha = False
            continue
        if texto.startswith("//", i) or texto.startswith("<!--", i):
            i = _js_fim_comentario_linha(texto, i)
            continue
        if texto.startswith("-->", i) and inicio_linha:
            i = _js_fim_comentario_linha(texto, i)
            continue
        if texto.startswith("/*", i):
            j = texto.find("*/", i + 2)
            if j < 0:
                raise _JSErro("comentario nao fechado")
            if _RE_QUEBRA.search(texto, i, j):
                inicio_linha = True
            i = j + 2
            continue
        if c in "\n\r\u2028\u2029":
            inicio_linha = True
            i += 1
            continue
        if _js_id_start(c) or (c == "\\"
                               and texto[i + 1:i + 2] == "u"):
            valor, i, _esc = _js_identificador(texto, i)
            if not valor:
                pura = False
                i += 1
                continue
            if valor not in ("true", "false", "null", "undefined",
                             "Infinity", "NaN"):
                pura = False
            inicio_linha = False
            continue
        if c == "{":
            nivel += 1
            pura = False  # objeto na interpolacao: nao afirma
        elif c == "}":
            nivel -= 1
            if nivel == 0:
                return i + 1, pura, legado
        if c not in " \t\v\f\u00a0\ufeff":
            inicio_linha = False
        i += 1
    raise _JSErro("interpolacao nao fechada")


def _js_regex(texto, i):
    """Regex literal validada: classe fechada, parenteses
    balanceados e flags validas sem duplicar (u+v juntos nao).
    /x/zz ou /( / e erro de sintaxe no JS: _JSErro aqui."""
    i += 1
    em_classe = False
    parenteses = 0
    while i < len(texto):
        c = texto[i]
        if c == "\\":
            i += 2
            continue
        if c == "[":
            em_classe = True
        elif c == "]":
            em_classe = False
        elif not em_classe and c == "(":
            parenteses += 1
        elif not em_classe and c == ")":
            parenteses -= 1
            if parenteses < 0:
                raise _JSErro("regex com ) a mais")
        elif c == "/" and not em_classe:
            if parenteses != 0:
                raise _JSErro("regex com ( nao fechado")
            i += 1
            inicio_flags = i
            while i < len(texto) and (texto[i].isalpha()
                                      or texto[i] in "_$"):
                i += 1
            flags = texto[inicio_flags:i]
            if (any(f not in "dgimsuvy" for f in flags)
                    or len(set(flags)) != len(flags)
                    or ("u" in flags and "v" in flags)):
                raise _JSErro("flags de regex invalidas: " + flags)
            return i
        elif c in ("\n", "\r"):
            break
        i += 1
    raise _JSErro("regex nao fechada")


_JS_ID_START_EXTRA = {"\u1885", "\u1886", "\u2118", "\u212e",
                      "\u309b", "\u309c"}
_JS_ID_CONT_EXTRA = {"\u00b7", "\u0387", "\u1369", "\u136a",
                     "\u136b", "\u136c", "\u136d", "\u136e",
                     "\u136f", "\u1370", "\u1371", "\u19da",
                     "\u200c", "\u200d"}


def _js_id_start(ch):
    if not ch:
        return False
    # U+2E2F (vertical tilde, categoria Lm no Python) NAO e
    # ID_Start no JS: chave crua ou escapada e SyntaxError no
    # navegador = incerteza aqui (v3.0.8, varredura de codepoints).
    if ch <= "\x7f":
        return ch in "_$" or ch.isalpha()
    return (ch != "\u2e2f"
            and (ch in _JS_ID_START_EXTRA
                 or unicodedata.category(ch) in
                 ("Lu", "Ll", "Lt", "Lm", "Lo", "Nl")))


def _js_id_continue(ch):
    if not ch:
        return False
    if ch <= "\x7f":
        return ch in "_$" or ch.isalnum()
    return (_js_id_start(ch) or ch in _JS_ID_CONT_EXTRA
            or unicodedata.category(ch) in
            ("Mn", "Mc", "Nd", "Pc"))


_RE_ID_ASCII = re.compile(r"[A-Za-z_$][A-Za-z0-9_$]*")


def _js_identificador(texto, i):
    """(valor, novo_i, teve_escape). Estrito igual ao JS (v3.0.5):
    x\u00b2, emoji escapado e digito escapado no inicio sao erro de
    sintaxe no navegador = _JSErro aqui, nunca identificador
    inventado. Escape unicode valido continua valendo (chave
    p\\u0061sta); teve_escape marca keyword escapada p/ o parser
    recusar tru\\u0065/v\\u0061r como keyword."""
    saida = []
    teve_escape = False
    m_ascii = _RE_ID_ASCII.match(texto, i)
    if m_ascii:
        j = m_ascii.end()
        seguinte = texto[j:j + 1]
        if not seguinte or not (
                (seguinte == "\\"
                 and texto[j + 1:j + 2] == "u")
                or (seguinte > "\x7f"
                    and _js_id_continue(seguinte))):
            return m_ascii.group(0), j, False
        # Continua com escape ou caractere nao-ASCII: funde no
        # caminho lento a partir do trecho ASCII ja lido.
        saida = list(m_ascii.group(0))
        i = j
    while i < len(texto):
        c = texto[i]
        if c == "\\" and texto[i + 1:i + 2] == "u":
            ch, i, _leg = _js_escape(texto, i, "identificador")
            if len(ch) != 1:
                raise _JSErro("escape unicode invalido")
            teve_escape = True
        elif _js_id_continue(c) or (not saida and _js_id_start(c)):
            ch = c
            i += 1
        else:
            break
        valido = (_js_id_start(ch) if not saida
                  else _js_id_continue(ch))
        if not valido:
            raise _JSErro("identificador invalido: %r" % ch)
        saida.append(ch)
    return "".join(saida), i, teve_escape


_JS_PONTUACAO = ("...", "**=", "&&=", "||=", "??=", "===", "!==",
                 ">>>", "<<=", ">>=", "**", "=>", "==", "!=", "<=",
                 ">=", "&&", "||", "??", "?.", "++", "--", "+=",
                 "-=", "*=", "/=", "%=", "&=", "|=", "^=", "<<",
                 ">>")
_JS_REGEX_APOS_ID = {"return", "typeof", "case", "delete", "void",
                     "in", "instanceof", "new", "yield", "await",
                     "do", "else", "of"}
# Keyword/reservada JS: escapada fora de chave de objeto e
# SyntaxError no navegador ("Keyword must not contain escaped
# characters"), inclusive o prefixo th\u0069s. (v3.0.8).
# window/self/globalThis/RADIO_CONFIG escapados sao identificador
# comum e valem; chave de objeto escapada ({tru\u0065: 1}) tambem
# vale e afirma igual ao JS.
_JS_KEYWORDS = {
    "await", "break", "case", "catch", "class", "const",
    "continue", "debugger", "default", "delete", "do", "else",
    "enum", "export", "extends", "false", "finally", "for",
    "function", "if", "import", "in", "instanceof", "let", "new",
    "null", "return", "static", "super", "switch", "this",
    "throw", "true", "try", "typeof", "var", "void", "while",
    "with", "yield", "implements", "interface", "package",
    "private", "protected", "public", "abstract", "boolean",
    "byte", "char", "double", "final", "float", "goto", "int",
    "long", "native", "short", "synchronized", "transient",
    "volatile"}


_JS_ESPACO = set(" \t\v\f\u00a0\ufeff")
_JS_QUEBRA = set("\n\r\u2028\u2029")
_RE_ESPACO_QUEBRA = re.compile("[ \t\v\f\u00a0\ufeff\n\r\u2028\u2029]+")
_RE_NUMERO_LEGADO = re.compile(
    r"0[0-9]+(?:\.(?:[0-9]*)?)?(?:[eE][+-]?[0-9]+)?")
_RE_NUMERO_BRUTO = re.compile(
    r"(?:0[xX][0-9a-fA-F_]+|0[bB][01_]+|0[oO][0-7_]+|"
    r"(?:[0-9][0-9_]*)?\.[0-9][0-9_]*(?:[eE][+-]?[0-9_]+)?|"
    r"[0-9][0-9_]*(?:\.(?:[0-9][0-9_]*)?)?"
    r"(?:[eE][+-]?[0-9_]+)?)")
_JS_PONT_POR_INICIAL = {}
for _pont in _JS_PONTUACAO:
    _JS_PONT_POR_INICIAL.setdefault(_pont[0], []).append(_pont)
_JS_PONT_POR_INICIAL = {k: tuple(v)
                        for k, v in _JS_PONT_POR_INICIAL.items()}
del _pont
_JS_NUMERO_OK = re.compile(
    r"(?:0[xX][0-9a-fA-F](?:_?[0-9a-fA-F])*"
    r"|0[bB][01](?:_?[01])*"
    r"|0[oO][0-7](?:_?[0-7])*"
    r"|(?:0|[1-9](?:_?[0-9])*)(?:\.(?:[0-9](?:_?[0-9])*)?)?"
    r"(?:[eE][+-]?[0-9](?:_?[0-9])*)?"
    r"|\.[0-9](?:_?[0-9])*(?:[eE][+-]?[0-9](?:_?[0-9])*)?)\Z")


def _js_double_inteiro(limpo, base):
    """Inteiro hex/octal/binario/legado como double JS (v3.0.7).

    O navegador guarda numero em double: precisao cai depois de
    2^53 (0x20000000000001 = 9007199254740992) e magnitude acima
    do teto vira Infinity (regra invalida avisada, igual ao app).
    Guardar int exato do Python fazia o Resumo afirmar o inteiro
    exato e crashar com OverflowError na taxa (1.0/a_cada)."""
    digitos = limpo[2:] if base != 8 or limpo[:2] in ("0o", "0O") \
        else limpo
    digitos = digitos.lstrip("0") or "0"
    # Acima de ~309 digitos decimais o double estoura: Infinity
    # sem montar int gigante de megabytes de digitos.
    teto_digitos = {2: 1100, 8: 400, 16: 300}[base]
    if len(digitos) > teto_digitos:
        return float("inf")
    try:
        return float(int(digitos, base))
    except OverflowError:
        return float("inf")


def _js_numero_texto(valor):
    """Numero como o JS imprime (Infinity, sem .0 em inteiro)."""
    if isinstance(valor, float):
        if valor != valor:
            return "NaN"
        if valor == float("inf"):
            return "Infinity"
        if valor == float("-inf"):
            return "-Infinity"
        if valor == 0:
            return "0"
        if valor == int(valor) and abs(valor) < 1e21:
            # JS imprime o decimal mais curto que volta ao mesmo
            # double (123456789012345680000), nao o inteiro exato
            # do double (…683968): expande o repr curto do Python.
            texto = repr(valor)
            if "e" not in texto:
                return texto[:-2] if texto.endswith(".0") else texto
            mantissa, expoente = texto.split("e")
            digitos = mantissa.replace(".", "").replace("-", "")
            casas = int(expoente) - (len(digitos) - 1)
            sinal = "-" if valor < 0 else ""
            return sinal + digitos + "0" * casas
        texto = repr(valor)
        if "e" in texto:
            mantissa, expoente = texto.split("e")
            exp = int(expoente)
            # JS so usa expoente fora de [1e-6, 1e21): fracao em
            # [1e-6, 1e-4) imprime decimal (0.00001, nao 1e-5).
            # Expande o repr curto do Python sem mudar os digitos.
            if 1e-6 <= abs(valor) < 1e21:
                sinal = "-" if valor < 0 else ""
                digitos = mantissa.replace(".", "").replace("-", "")
                ponto = exp + 1  # digitos antes do ponto decimal
                if ponto <= 0:
                    return sinal + "0." + "0" * (-ponto) + digitos
                if ponto >= len(digitos):
                    return sinal + digitos + "0" * (ponto
                                                     - len(digitos))
                return sinal + digitos[:ponto] + "." + digitos[ponto:]
            sinal = "+" if exp >= 0 else "-"
            return "%se%s%d" % (mantissa, sinal, abs(exp))
        return texto
    return repr(valor)


def _js_tokenizar(texto):
    """Tokens (tipo, valor); ("nl", None) marca quebra de linha
    entre tokens (ASI). Whitespace so o do JS (BOM incluido;
    \x85/\x1c nao sao espaco no JS). Regex qualquer e template
    com interpolacao viram "incerto" (v3.0.5: nao se afirma
    validacao semantica de regex nem valor de template)."""
    tokens = _JSTokens()
    i = 0
    quebra_pendente = False
    inicio_linha = True  # p/ comentario HTML --> (script classico)
    anterior = None  # ultimo token nao-nl (decide regex x divisao)

    def emitir(tipo, valor):
        nonlocal quebra_pendente, inicio_linha, anterior
        inicio_linha = False
        if quebra_pendente and tokens:
            tokens.append(("nl", None))
        quebra_pendente = False
        tok = (tipo, valor)
        tokens.append(tok)
        anterior = tok
        if tipo == "ide":
            tokens.tem_ide = True
        elif tipo in ("incerto", "puro"):
            tokens.tem_incerto = True
        if len(tokens) > TETO_CONFIG_TOKENS:
            raise _JSTetoErro(
                "insercoesAutomaticas: nao consegui ler com "
                "certeza o config.js - acima do teto de leitura "
                "do Resumo (%d tokens; teto TETO_CONFIG_TOKENS). "
                "O Resumo nao afirma quais regras valem; vale o "
                "que o app mostra no console. Enxugue o "
                "config.js (campo gigante) e gere de novo."
                % TETO_CONFIG_TOKENS)

    while i < len(texto):
        c = texto[i]
        if c in _JS_ESPACO or c in _JS_QUEBRA:
            # Corrida de espaco/quebra em bloco (regex em C).
            m_esp = _RE_ESPACO_QUEBRA.match(texto, i)
            if _RE_QUEBRA.search(texto, i, m_esp.end()):
                quebra_pendente = True
                inicio_linha = True
            i = m_esp.end()
            continue
        if c > "\x7f" and unicodedata.category(c) == "Zs":
            i += 1
            continue
        if (c == "/" and texto.startswith("//", i)) \
                or (c == "<" and texto.startswith("<!--", i)):
            # Comentario de linha; <!-- e o comentario HTML de
            # abertura do script classico, igual ao navegador.
            i = _js_fim_comentario_linha(texto, i)
            continue
        if c == "-" and inicio_linha \
                and texto.startswith("-->", i):
            # Comentario HTML de fechamento: so no inicio da
            # linha logica; no meio e -- seguido de > (expressao).
            i = _js_fim_comentario_linha(texto, i)
            continue
        if c == "/" and texto.startswith("/*", i):
            j = texto.find("*/", i + 2)
            if j < 0:
                raise _JSErro("comentario nao fechado")
            if _RE_QUEBRA.search(texto, i, j):
                quebra_pendente = True
                inicio_linha = True
            i = j + 2
            continue
        if c in ("'", '"'):
            valor, i, leg, exata = _js_string(texto, i)
            tokens.legado_octal = tokens.legado_octal or leg
            valor = _JSStr(valor)
            valor.exata_use_strict = exata
            emitir("str", valor)
            inicio_linha = False
            continue
        if c == "`":
            valor, i, _pura, leg = _js_template(texto, i)
            tokens.legado_octal = tokens.legado_octal or leg
            if valor is not None:
                emitir("tpl", valor)  # texto, mas nao e chave
            else:
                emitir("incerto", None)  # template com ${}
            inicio_linha = False
            continue
        if c in "0123456789" or (c == "."
                                 and texto[i + 1:i + 2] in "0123456789"
                                 and texto[i + 1:i + 2]):
            # match com posicao: texto[i:] copiava o resto do
            # arquivo a cada numero (quadratico, v3.1.0).
            m = _RE_NUMERO_BRUTO.match(texto, i)
            bruto = m.group(0)
            i += len(bruto)
            # Numero estrito igual ao JS: 0x_8, 0b_1000, 0_1, octal
            # legado 010, underscore duplo/na borda = erro de
            # sintaxe no navegador, incerteza aqui.
            simples = bruto.isdigit() and \
                (bruto == "0" or not bruto.startswith("0"))
            legado_num = not simples and len(bruto) > 1 \
                and bruto[0] == "0" and bruto[1].isdigit() \
                and bool(_RE_NUMERO_LEGADO.fullmatch(bruto)) \
                and not _JS_NUMERO_OK.match(bruto)
            if legado_num:
                inteiro = re.split(r"[.eE]", bruto)[0]
                if ("." in bruto or "e" in bruto or "E" in bruto) \
                        and not any(d in inteiro for d in "89"):
                    raise _JSErro("numero fora do padrao: " + bruto)
                # 010 = 8, 08 = 8, 018 = 18 (sloppy); com
                # "use strict" vira incerteza em quem chama.
                tokens.legado_octal = True
            elif not simples and not _JS_NUMERO_OK.match(bruto):
                raise _JSErro("numero fora do padrao: " + bruto)
            prox = texto[i:i + 1]
            if prox == "n":  # BigInt: nao e numero comum
                depois = texto[i + 1:i + 2]
                if depois and (_js_id_continue(depois)
                               or depois == "\\"):
                    raise _JSErro("numero colado em identificador")
                emitir("incerto", None)
                i += 1
                continue
            if prox and (_js_id_start(prox) or prox in "0123456789"
                         or prox == "\\"):
                raise _JSErro("numero colado em identificador")
            limpo = bruto.replace("_", "")
            try:
                if legado_num and "." not in limpo \
                        and "e" not in limpo and "E" not in limpo \
                        and not any(d in limpo for d in "89"):
                    valor = _js_double_inteiro(limpo, 8)
                elif limpo[:2] in ("0x", "0X"):
                    valor = _js_double_inteiro(limpo, 16)
                elif limpo[:2] in ("0b", "0B"):
                    valor = _js_double_inteiro(limpo, 2)
                elif limpo[:2] in ("0o", "0O"):
                    valor = _js_double_inteiro(limpo, 8)
                else:
                    valor = float(limpo)
            except ValueError:
                raise _JSErro("numero invalido: " + bruto)
            emitir("num", valor)
            continue
        if _js_id_start(c) or (c == "\\"
                               and texto[i + 1:i + 2] == "u"):
            valor, i, teve_escape = _js_identificador(texto, i)
            if not valor:
                raise _JSErro("identificador invalido")
            emitir("ide" if teve_escape else "id", valor)
            continue
        if c == "/":
            regex_ok = (
                anterior is None
                or (anterior[0] == "pont"
                    and anterior[1] not in (")", "]", "}", "++", "--"))
                or (anterior[0] == "id"
                    and anterior[1] in _JS_REGEX_APOS_ID))
            if regex_ok:
                i = _js_regex(texto, i)
                emitir("incerto", None)  # regex qualquer: incerto
                continue
        if c in ("@", "#", "\\") or ord(c) < 32 or ord(c) == 127:
            # Fora da pontuacao JS em script classico (inclui
            # \x85/\x1c, que o Python chama de espaco e o JS nao).
            raise _JSErro("caractere invalido no config: %r" % c)
        for pont in _JS_PONT_POR_INICIAL.get(c, ()):
            if texto.startswith(pont, i):
                emitir("pont", pont)
                i += len(pont)
                break
        else:
            emitir("pont", c)
            i += 1
    tokens.append(("fim", None))
    return tokens


class _JSParser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        # Fail-closed TOTAL (v3.0.5): qualquer ocorrencia impura
        # marca o parser inteiro, mesmo sobrescrita por chave
        # duplicada depois - duplicada nao lava incerteza.
        self.impuro = False
        self.nos = 0  # teto de nos (v3.1.0), ver TETO_CONFIG_NOS

    def atual(self):
        return self.tokens[self.pos]

    def avancar(self):
        tok = self.tokens[self.pos]
        if self.pos < len(self.tokens) - 1:
            self.pos += 1
        return tok

    def eh_pont(self, valor):
        tok = self.tokens[self.pos]
        return tok[0] == "pont" and tok[1] == valor

    def esperar_pont(self, valor):
        if not self.eh_pont(valor):
            raise _JSErro("esperado %r, veio %r" % (valor, self.atual()))
        self.avancar()

    def pular_expressao(self):
        """Pula ate , ] } de nivel 0 (sem consumir o delimitador)."""
        nivel = 0
        while True:
            tipo, valor = self.atual()
            if tipo == "fim":
                return
            if tipo == "pont":
                if valor in ("[", "{", "("):
                    nivel += 1
                elif valor in ("]", "}", ")"):
                    if nivel == 0:
                        return
                    nivel -= 1
                elif valor == "," and nivel == 0:
                    return
                elif valor == ";" and nivel == 0:
                    return
            self.avancar()

    def valor(self, profundidade=0):
        self.nos += 1
        if self.nos > TETO_CONFIG_NOS:
            raise _JSTetoErro(
                "insercoesAutomaticas: nao consegui ler com "
                "certeza o config.js - acima do teto de leitura "
                "do Resumo (%d nos/valores; teto "
                "TETO_CONFIG_NOS). O Resumo nao afirma quais "
                "regras valem; vale o que o app mostra no "
                "console. Enxugue o config.js (campo gigante) "
                "e gere de novo." % TETO_CONFIG_NOS)
        if profundidade > 100:
            raise _JSErro("aninhamento fundo demais")
        tipo, valor = self.atual()
        if tipo == "puro":
            self.avancar()
            self.impuro = True
            resultado = _JSPuro()
        elif tipo in ("str", "tpl", "num"):
            self.avancar()
            resultado = valor
        elif tipo == "incerto":
            self.avancar()
            self.impuro = True
            resultado = _JSIncerto()
        elif self.eh_pont("{"):
            resultado = self.objeto(profundidade)
        elif self.eh_pont("["):
            resultado = self.lista(profundidade)
        elif self.eh_pont("("):
            self.avancar()
            resultado = self.valor(profundidade + 1)
            if self.eh_pont(")"):
                self.avancar()
            else:
                self.pular_expressao()
                if self.eh_pont(")"):
                    self.avancar()
                self.impuro = True
                resultado = _JSIncerto()
        elif self.eh_pont("-") or self.eh_pont("+"):
            sinal = -1 if valor == "-" else 1
            self.avancar()
            interno = self.valor(profundidade + 1)
            if isinstance(interno, (int, float)) and \
                    not isinstance(interno, bool):
                resultado = sinal * interno
            else:
                self.impuro = True
                resultado = _JSIncerto()
        elif tipo == "ide":
            # Identificador com escape em posicao de valor:
            # keyword escapada (tru\\u0065) e erro de sintaxe e
            # nome escapado e expressao - incerteza total.
            self.avancar()
            self.impuro = True
            resultado = _JSIncerto()
        elif tipo == "id":
            self.avancar()
            if valor == "true":
                resultado = True
            elif valor == "false":
                resultado = False
            elif valor == "null":
                resultado = None
            elif valor == "undefined":
                resultado = _JSUndefined()
            elif valor == "Infinity":
                resultado = float("inf")
            elif valor == "NaN":
                resultado = float("nan")
            else:
                self.impuro = True
                resultado = _JSIncerto()
        else:
            # Operador unario/funcao/etc: pula o operando.
            self.avancar()
            self.impuro = True
            resultado = _JSIncerto()
            if self.atual()[0] != "fim" and not (
                    self.atual()[0] == "pont"
                    and self.atual()[1] in (",", "]", "}", ";")):
                self.valor(profundidade + 1)
        # Posfixo/operador depois do literal: vira expressao incerta
        # ("a" + "b", obj.campo, f(), a ? b : c...), exceto
        # delimitadores que encerram o valor.
        tipo, valor = self.atual()
        if tipo == "pont" and valor not in (",", "]", "}", ")", ";",
                                            ":"):
            self.pular_expressao()
            self.impuro = True
            return _JSIncerto()
        if tipo in ("id", "ide") and valor in ("instanceof", "in"):
            self.pular_expressao()
            self.impuro = True
            return _JSIncerto()
        if tipo in ("str", "tpl", "num", "incerto", "puro"):
            # Literal colado em literal (1 2, "a" "b"): sintaxe
            # invalida no JS, nunca valor afirmado.
            self.impuro = True
            return _JSIncerto()
        return resultado

    def objeto(self, profundidade=0):
        self.esperar_pont("{")
        obj = _JSObjeto()
        desde_spread = set()  # chaves definidas desde o ultimo spread
        while not self.eh_pont("}"):
            if self.atual()[0] == "fim":
                raise _JSErro("objeto nao fechado")
            if self.eh_pont("..."):
                self.avancar()
                self.valor(profundidade + 1)
                self.impuro = True
                obj.spread = True
                # So as chaves desde o ultimo spread podem ter
                # saido de incertos; recopiar todas a cada spread
                # era quadratico em objeto gigante (v3.1.0).
                obj.incertos.update(desde_spread)
                desde_spread.clear()
                obj.resolvidos.clear()
            else:
                tipo, valor = self.atual()
                chave = None
                if tipo in ("id", "ide", "str"):
                    chave = valor
                    self.avancar()
                    # get/set/metodo: valor nao literal. get/set
                    # escapado (g\\u0065t) e erro de sintaxe no JS.
                    if tipo == "ide" and chave in ("get", "set") and \
                            self.atual()[0] in ("id", "ide", "str",
                                                "num") and \
                            not self.eh_pont(":"):
                        self.impuro = True
                        self.pular_expressao()
                        chave = None
                    elif chave in ("get", "set") and \
                            self.atual()[0] in ("id", "ide", "str",
                                                "num") and \
                            not self.eh_pont(":"):
                        chave = self.avancar()[1]
                        self.pular_expressao()
                        self.impuro = True
                        obj[chave] = _JSIncerto()
                        desde_spread.add(chave)
                        obj.incertos.add(chave)
                        obj.nao_literal = True
                        chave = None
                    elif self.eh_pont("("):
                        self.pular_expressao()
                        self.impuro = True
                        obj[chave] = _JSIncerto()
                        desde_spread.add(chave)
                        obj.incertos.add(chave)
                        obj.nao_literal = True
                        chave = None
                    if chave == "__proto__":
                        self.impuro = True
                        obj.proto = True
                elif tipo == "num":
                    chave = _js_numero_texto(valor)
                    self.avancar()
                elif self.eh_pont("["):
                    self.avancar()
                    self.impuro = True
                    self.pular_expressao()
                    if self.eh_pont("]"):
                        self.avancar()
                    obj.spread = True  # chave computada: pode ser
                    # qualquer nome, inclusive o que procuramos
                    obj.resolvidos.clear()
                    if self.eh_pont(":"):
                        self.avancar()
                        self.valor(profundidade + 1)
                    chave = None
                else:
                    raise _JSErro("chave de objeto invalida: %r"
                                  % (self.atual(),))
                if chave is not None:
                    if self.eh_pont(":"):
                        self.avancar()
                        obj[chave] = self.valor(profundidade + 1)  # duplicada: ultima
                    else:
                        self.impuro = True
                        obj[chave] = _JSIncerto()  # shorthand {pasta}
                    obj.incertos.discard(chave)
                    obj.resolvidos.add(chave)
                    desde_spread.add(chave)
            if self.eh_pont(","):
                self.avancar()
                continue
            break
        self.esperar_pont("}")
        return obj

    def lista(self, profundidade=0):
        self.esperar_pont("[")
        itens = []
        while not self.eh_pont("]"):
            if self.atual()[0] == "fim":
                raise _JSErro("lista nao fechada")
            if self.eh_pont(","):
                itens.append(_JSBuraco())  # buraco: motor pula
                self.avancar()
                continue
            if self.eh_pont("..."):
                self.avancar()
                self.valor(profundidade + 1)
                self.impuro = True
                itens.append(_JSIncerto())
            else:
                itens.append(self.valor(profundidade + 1))
            if self.eh_pont(","):
                self.avancar()
                continue
            break
        self.esperar_pont("]")
        return itens


def _js_puro(valor):
    """Literal puro recursivo: sem expressao/spread/computada/
    getter/metodo/__proto__ em nivel nenhum (expressao em outro
    campo pode lancar/mutar e derrubar o script inteiro)."""
    pilha = [valor]
    while pilha:
        atual = pilha.pop()
        if isinstance(atual, _JSIncerto):
            return False
        if isinstance(atual, _JSObjeto):
            if atual.spread or atual.proto or atual.nao_literal:
                return False
            pilha.extend(atual.values())
        elif isinstance(atual, list):
            pilha.extend(atual)
    return True


def _vinheta_normalizada(valor, padrao=3):
    """vinhetaACada igual ao motor (v3.2.2): inteiro
    0..999; fracao/abaixo do minimo/tipo errado = invalido
    e vale o nivel seguinte (padrao); acima de 999 corta
    em 999. Sem floor."""
    if isinstance(valor, bool) or \
            not isinstance(valor, (int, float)) or \
            valor != valor or valor in (float("inf"),
                                        float("-inf")) or \
            int(valor) != valor or valor < 0:
        return padrao
    return min(int(valor), 999)


def _horario_bloco(valor, permitir24):
    if not isinstance(valor, str):
        return None
    # So digito ASCII: o \d do JS nao le digito Unicode
    # (fullwidth/arabico) e o app volta ao padrao 00:00/24:00.
    m = re.fullmatch(r"([0-9]{1,2}):([0-9]{2})", _js_trim(valor))
    if not m:
        return None
    h, minuto = int(m.group(1)), int(m.group(2))
    if minuto > 59 or h > 24 or (h == 24 and not permitir24) \
            or (h == 24 and minuto != 0):
        return None
    return h * 60 + minuto


def _js_slice40(nome):
    """slice(0, 40) do JS: 40 unidades UTF-16, sem deixar
    surrogate solto no fim (imprimir Resumo nao pode crashar)."""
    unidades = nome.encode("utf-16-le", "surrogatepass")[:80]
    texto = unidades.decode("utf-16-le", "surrogatepass")
    if texto and 0xD800 <= ord(texto[-1]) <= 0xDBFF:
        texto = texto[:-1]
    return texto


def _pior_vinheta(config, avisos=None):
    """(a_cada_pior, fonte): pior vinhetaACada APLICAVEL (v3.0.6).

    Igual ao app/motor: bloco vencedor por dia/minuto (primeiro
    que casa, atravessando a meia-noite) manda; sem bloco no
    minuto vale o config geral; bloco sem vinhetaACada usa o
    geral; vinhetaACada invalida no bloco cai para o geral
    efetivo (motor/app), nao vira 3 isolado. Bloco
    sombreado por outro nunca aplica e nao conta.
    Saturacao soma esta taxa, nao so a do config geral. Fonte
    com teto igual ao app (v3.1.1): primeiras 5 + "e mais N
    fonte(s)". Dias gigante duplicado deduplica/corta p/ 0-6
    unicos em C, com aviso agregado nomeando o corte."""
    geral = _vinheta_normalizada(config.get("vinhetaACada"))
    brutos = config.get("blocos")
    blocos = []
    dias_cortados = 0
    dias_maior = 0
    if isinstance(brutos, list) and brutos:
        # Teto igual ao app/motor (v3.0.9): primeiras BLOCOS_MAX
        # entradas da lista bruta; aviso em _config_insercoes_brutas.
        for bloco in brutos[:BLOCOS_MAX]:
            if not isinstance(bloco, _JSObjeto):
                continue
            ini = _horario_bloco(bloco.get("inicio"), False)
            fim = _horario_bloco(bloco.get("fim"), True)
            dias_brutos = bloco.get("dias")
            dias, cortado = _dias_unicos_validos(
                dias_brutos, permitir_float=True)
            if cortado:
                dias_cortados += 1
                dias_maior = max(dias_maior, len(dias_brutos))
            nome = bloco.get("nome")
            blocos.append({
                "nome": nome if isinstance(nome, str)
                        else "Programacao",
                "ini": 0 if ini is None else ini,
                "fim": 1440 if fim is None else fim,
                "dias": dias or list(range(7)),
                # undefined no bloco = sem sobrescrita: usa o
                # geral. Valor presente invalido tambem cai
                # para o geral efetivo (v3.2.2, motor/app);
                # acima de 999 corta em 999.
                "vinheta": (_vinheta_normalizada(
                    bloco.get("vinhetaACada"), geral)
                    if "vinhetaACada" in bloco
                    and not isinstance(bloco.get("vinhetaACada"),
                                       _JSUndefined)
                    else None),
            })
    if avisos is not None and dias_cortados:
        avisos.append(_aviso_dias_cortados(
            dias_cortados, dias_maior,
            ("config.blocos", "bloco(s)")))
    if not blocos:
        return geral, "config geral"
    aplicaveis = {}  # a_cada -> {fontes}
    # Cobertura de intervalos (v3.0.9), igual ao app: bloco vence
    # em algum minuto sse o intervalo dele nao esta todo coberto
    # pelos anteriores naquele dia. Sem varrer 7 x 1440 x blocos
    # (5.000 blocos travavam Resumo e app).
    for dia in range(7):
        ontem = (dia + 6) % 7
        cobertos = []  # intervalos [ini, fim) disjuntos, ordenados

        def descoberto(ini, fim):
            cursor = ini
            for a, b in cobertos:
                if b <= cursor:
                    continue
                if a > cursor:
                    return True
                cursor = max(cursor, b)
                if cursor >= fim:
                    return False
            return cursor < fim

        def cobrir(ini, fim):
            novos, novo_ini, novo_fim, inserido = [], ini, fim, False
            for a, b in cobertos:
                if b < novo_ini:
                    novos.append((a, b))
                elif a > novo_fim:
                    if not inserido:
                        novos.append((novo_ini, novo_fim))
                        inserido = True
                    novos.append((a, b))
                else:
                    novo_ini = min(novo_ini, a)
                    novo_fim = max(novo_fim, b)
            if not inserido:
                novos.append((novo_ini, novo_fim))
            cobertos[:] = novos

        for bloco in blocos:
            if bloco["ini"] == bloco["fim"]:
                continue
            intervalos = []
            if bloco["ini"] < bloco["fim"]:
                if dia in bloco["dias"]:
                    intervalos.append((bloco["ini"], bloco["fim"]))
            else:
                if dia in bloco["dias"]:
                    intervalos.append((bloco["ini"], 1440))
                if ontem in bloco["dias"] and bloco["fim"] > 0:
                    intervalos.append((0, bloco["fim"]))
            if any(descoberto(a, b) for a, b in intervalos):
                if bloco["vinheta"] is None:
                    a_cada, fonte = geral, "config geral"
                else:
                    a_cada = bloco["vinheta"]
                    fonte = "bloco '%s'" % _js_slice40(bloco["nome"])
                aplicaveis.setdefault(a_cada, set()).add(fonte)
            for a, b in intervalos:
                cobrir(a, b)
        if descoberto(0, 1440):
            aplicaveis.setdefault(geral, set()).add("config geral")
    positivos = [a for a in aplicaveis if a > 0]
    if not positivos:
        return 0, "config geral"
    pior = min(positivos)
    # Ordem igual ao sort() do app (UTF-16): nome astral (emoji,
    # surrogate D83D...) vem antes de BMP alto (U+FFFD); o sorted
    # do Python por codepoint invertia os dois (v3.0.8). Teto de
    # fontes listadas igual ao app (v3.1.1): 5 + total omitido.
    fontes = sorted(
        aplicaveis[pior],
        key=lambda fonte: fonte.encode("utf-16-be", "surrogatepass"))
    fonte_txt = " + ".join(fontes[:FONTES_SATURACAO_MAX])
    if len(fontes) > FONTES_SATURACAO_MAX:
        fonte_txt += (" + e mais %d fonte(s)"
                      % (len(fontes) - FONTES_SATURACAO_MAX))
    return pior, _nome_seguro(fonte_txt)


def _eh_nome_exemplo(valor):
    """Nome de exemplo mesmo com caixa/acento/espaco mudados
    ('sua radio', 'Sua Rádio', 'SUA  RADIO FM'): normaliza sem
    acento/caixa e casa 'sua radio' sozinho ou com sufixo."""
    if not isinstance(valor, str):
        return False
    normal = unicodedata.normalize("NFKD", valor)
    normal = "".join(c for c in normal
                     if not unicodedata.combining(c)).lower()
    normal = re.sub(r"[^a-z0-9]+", " ", normal).strip()
    return normal == "sua radio" or normal.startswith("sua radio ")


# SHA256 da logo de exemplo do pacote: trocar so o nome no
# config nao pode silenciar o aviso com a logo velha no ar.
_LOGO_EXEMPLO_SHA256 = (
    "5e3ba703ee0b2dd7a0011d7e1255ef1c34c024579c50a644dd9fe62c5c65077a")
# SHA256 dos icones de exemplo (v3.1.2): mesmo gate da logo -
# trocar nome/manifest nao silencia icone velho no ar.
_ICONES_EXEMPLO_SHA256 = {
    "icons/icon-192.png":
        "c1f7f8838b1bb5fa07f30f0d6b9bcdb2fd8291d6cfd7ff4c75c6ae6b4b718480",
    "icons/icon-512.png":
        "560825f9ecefdec1c7250a83576fe118d9b7ab8de282c8651f1ed3f9d9589592",
}


def _variantes_caixa(base, rel):
    """Caminhos reais iguais a rel sem diferenciar caixa."""
    niveis = [(Path(base), "")]
    for parte in rel.split("/"):
        proximos = []
        for atual, prefixo in niveis:
            try:
                filhos = list(atual.iterdir())
            except OSError:
                continue
            for filho in sorted(filhos, key=lambda f: f.name):
                if filho.name.lower() == parte.lower():
                    proximos.append(
                        (filho, (prefixo + "/" + filho.name)
                         .strip("/")))
        niveis = proximos
        if not niveis:
            break
    return [rel_real for _caminho, rel_real in niveis]


def _normalizar_alvo_web(alvo):
    """Alvo de src/href como o navegador resolve (v3.2.2):
    %2E vira ponto, ?v=2/#frag nao muda o arquivo, ./ sai.
    Sem isto app%2Ejs/app.js?v=2 viravam falso INUTIL."""
    from urllib.parse import unquote
    alvo = unquote(str(alvo).strip())
    alvo = alvo.split("?")[0].split("#")[0]
    while alvo.startswith("./"):
        alvo = alvo[2:]
    return alvo


def _attr_html(attrs, nome):
    """Valor do atributo (aspas simples/duplas ou SEM
    aspas, HTML valido) ou None. data-src nao e src."""
    m = re.search(
        r"(?<![-\w])" + nome + r"\s*=\s*"
        r"(?:\"([^\"]*)\"|'([^']*)'|([^\s>]+))",
        attrs, re.IGNORECASE)
    if not m:
        return None
    return next(g for g in m.groups() if g is not None)


def _js_sem_codigo(texto):
    """True se o JS e so comentario/espaco (app/motor
    presente mas inutil, v3.2.2)."""
    sem = re.sub(r"/\*.*?\*/", "", texto, flags=re.DOTALL)
    sem = re.sub(r"//[^\n]*", "", sem)
    return not sem.strip(" \t\r\n;")


def _png_estrutura_inutil(dados, largura, altura):
    """Motivo de PNG presente-mas-inutil alem dos chunks
    (v3.2.2): IHDR invalido, tipo 3 (paleta) sem PLTE,
    IDAT que nao descomprime (zlib). None = estrutura ok.
    dados = arquivo inteiro (<= teto de leitura)."""
    if len(dados) < 33:
        return "PNG truncado"
    bit_depth = dados[24]
    color_type = dados[25]
    combos = {0: (1, 2, 4, 8, 16), 2: (8, 16),
              3: (1, 2, 4, 8), 4: (8, 16), 6: (8, 16)}
    if color_type not in combos or \
            bit_depth not in combos[color_type]:
        return ("PNG com IHDR invalido (bit depth %d, "
                "color type %d: o navegador recusa)"
                % (bit_depth, color_type))
    if dados[26] != 0 or dados[27] != 0 or \
            dados[28] not in (0, 1):
        return ("PNG com IHDR invalido (compressao/filtro/"
                "interlace fora do padrao)")
    pos = 8
    tem_plte = False
    idats = []
    while pos + 12 <= len(dados):
        tam = int.from_bytes(dados[pos:pos + 4], "big")
        tipo = dados[pos + 4:pos + 8]
        fim = pos + 12 + tam
        if fim > len(dados):
            break
        if tipo == b"PLTE":
            tem_plte = tam > 0 and tam % 3 == 0
            if not tem_plte:
                return ("PNG com PLTE invalida (tamanho %d "
                        "nao e multiplo de 3)" % tam)
        elif tipo == b"IDAT" and tam > 0:
            idats.append(dados[pos + 8:pos + 8 + tam])
        elif tipo == b"IEND":
            break
        pos = fim
    if color_type == 3 and not tem_plte:
        return ("PNG tipo 3 (paleta) sem PLTE: presente "
                "mas inutil, nao mostra nada")
    if idats:
        import zlib as _zlib
        canais = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[color_type]
        bits_linha = largura * canais * bit_depth
        esperado = altura * (1 + (bits_linha + 7) // 8)
        teto_saida = esperado * 2 + 65536
        try:
            descomp = _zlib.decompressobj()
            saida = descomp.decompress(
                b"".join(idats), teto_saida + 1)
            if len(saida) > teto_saida or \
                    not descomp.eof:
                return ("PNG com IDAT invalido (dados da "
                        "imagem nao descomprimem no tamanho "
                        "do IHDR: presente mas inutil)")
        except Exception:
            return ("PNG com IDAT corrompido (zlib nao "
                    "descomprime: presente mas inutil, nao "
                    "mostra nada)")
    return None


def _avisos_exemplo_arquivos(base):
    """Exemplo fora do config (v3.0.8): manifest.webmanifest com
    name/short_name de exemplo, logo/logo.png byte a byte igual
    a de exemplo e <title> do index.html de exemplo avisam
    nomeando cada um, mesmo com o nome do config ja trocado."""
    base = Path(base)
    partes = []
    manifesto = None
    if not (base / "manifest.webmanifest").is_file():
        partes.append("manifest.webmanifest AUSENTE (o app "
                      "instalado fica sem nome/icone; restaure "
                      "o do pacote e troque nome/icones)")
    else:
        try:
            texto_manifesto = _ler_texto_teto(
                base / "manifest.webmanifest", 262144)
            if len(texto_manifesto) > 262144:
                raise ValueError("manifest gigante")
            manifesto = json.loads(texto_manifesto)
        except RecursionError:
            partes.append("manifest.webmanifest com JSON "
                          "profundo demais (aninhamento absurdo): "
                          "corrija para o formato simples do "
                          "pacote")
        except (OSError, ValueError):
            partes.append("manifest.webmanifest ilegivel/JSON "
                          "invalido: corrija para o formato "
                          "simples do pacote")
    if manifesto is not None and not isinstance(manifesto, dict):
        partes.append("manifest.webmanifest inutil (nao e um "
                      "objeto JSON com name/icons: o app "
                      "instalado fica sem nome/icone; restaure "
                      "o do pacote)")
    if isinstance(manifesto, dict) and not (
            (isinstance(manifesto.get("name"), str)
             and manifesto["name"].strip())
            or (isinstance(manifesto.get("short_name"), str)
                and manifesto["short_name"].strip())):
        partes.append("manifest.webmanifest sem name/"
                      "short_name de verdade (ausente ou so "
                      "espacos: app instalado sem nome; "
                      "preencha o nome da radio)")
    if isinstance(manifesto, dict) and any(
            campo in manifesto
            and not isinstance(manifesto.get(campo), str)
            for campo in ("name", "short_name")):
        partes.append(
            "manifest.webmanifest com name/short_name que nao "
            "e texto (numero/lista/objeto: o navegador ignora "
            "e o app instalado fica sem nome; preencha texto)")
    if isinstance(manifesto, dict):
        start_url = manifesto.get("start_url")
        if isinstance(start_url, str) and start_url.strip():
            # start_url outra (v3.2.1): externa, absoluta,
            # ../ ou pagina que nao e a do app abre o app
            # instalado no lugar errado/fora do escopo.
            bruto_start = start_url.strip()
            alvo_start = bruto_start.split("?")[0] \
                .split("#")[0]
            while alvo_start.startswith("./"):
                alvo_start = alvo_start[2:]
            if "://" in bruto_start or \
                    bruto_start.startswith("//"):
                partes.append(
                    "manifest.webmanifest start_url externa "
                    "%s (app instalado abre fora da radio; "
                    "corrija para '.')"
                    % _curto(bruto_start, 80))
            elif bruto_start.startswith("/") or \
                    alvo_start.startswith("../") or \
                    alvo_start == "..":
                partes.append(
                    "manifest.webmanifest start_url %s fora "
                    "da pasta do app (absoluta/../ quebra em "
                    "subpasta do Pages; corrija para '.')"
                    % _curto(bruto_start, 80))
            elif alvo_start and alvo_start not in (
                    ".", "index.html"):
                if not (base / alvo_start).exists():
                    partes.append(
                        "manifest.webmanifest start_url "
                        "aponta %s INEXISTENTE (app "
                        "instalado abre em 404; corrija "
                        "para '.' ou o arquivo certo)"
                        % _curto(alvo_start, 80))
                else:
                    partes.append(
                        "manifest.webmanifest start_url "
                        "aponta %s, que nao e a pagina da "
                        "radio (app instalado abre em outra "
                        "pagina; corrija para '.' ou "
                        "index.html)"
                        % _curto(alvo_start, 80))
        elif start_url is not None and not isinstance(
                start_url, str):
            partes.append(
                "manifest.webmanifest start_url que nao e "
                "texto (o navegador ignora; use '.')")
    if isinstance(manifesto, dict):
        # display/scope (v3.2.2): display invalido/browser
        # nao instala como app; scope fora da pasta quebra
        # o app instalado em subpasta do Pages.
        display = manifesto.get("display")
        if display is not None and display not in (
                "standalone", "fullscreen", "minimal-ui"):
            partes.append(
                "manifest.webmanifest display %s (invalido "
                "ou browser: nao abre como app instalado; "
                "use standalone)" % _repr_curto(display))
        scope = manifesto.get("scope")
        if scope is not None:
            scope_txt = scope.strip() \
                if isinstance(scope, str) else ""
            scope_alvo = _normalizar_alvo_web(scope_txt)
            if not isinstance(scope, str) or \
                    "://" in scope_txt or \
                    scope_txt.startswith("//") or \
                    scope_alvo.startswith("/") or \
                    scope_alvo.startswith("../") or \
                    scope_alvo == "..":
                partes.append(
                    "manifest.webmanifest scope %s fora da "
                    "pasta do app (corrija para '.')"
                    % _repr_curto(scope))
            elif scope_alvo not in ("", ".", "index.html"):
                partes.append(
                    "manifest.webmanifest scope %s nao e a "
                    "pasta da radio (start_url fica fora do "
                    "escopo; corrija para '.')"
                    % _curto(scope_txt, 80))
        # Nome divergente do config (v3.2.2): app instalado
        # com outro nome que o da pagina.
        try:
            _txt_cfg = _ler_texto_teto(
                base / "config.js", TETO_CONFIG_CHARS + 1)
            _estado_cfg, _cfg_obj, _av_cfg = \
                _config_objeto_literal(_txt_cfg)
        except Exception:
            _estado_cfg, _cfg_obj = "incerto", None
        if _estado_cfg == "ok" and isinstance(
                _cfg_obj, dict):
            nome_cfg = _cfg_obj.get("nome")
            nome_man = manifesto.get("name")
            if isinstance(nome_cfg, str) and \
                    nome_cfg.strip() and \
                    not _eh_nome_exemplo(nome_cfg) and \
                    isinstance(nome_man, str) and \
                    nome_man.strip() and \
                    nome_man.strip() != nome_cfg.strip():
                partes.append(
                    "manifest.webmanifest name %s diferente "
                    "do nome do config.js %s (app instalado "
                    "com outro nome; sincronize na "
                    "ferramenta)"
                    % (_curto(nome_man.strip(), 60),
                       _curto(nome_cfg.strip(), 60)))
    if isinstance(manifesto, dict) and (
            _eh_nome_exemplo(manifesto.get("name"))
            or _eh_nome_exemplo(manifesto.get("short_name"))):
        partes.append("manifest.webmanifest (name/short_name de "
                      "exemplo: e o nome do app instalado)")
    if isinstance(manifesto, dict) and (
            _tem_surrogate(manifesto.get("name"))
            or _tem_surrogate(manifesto.get("short_name"))):
        partes.append("manifest.webmanifest (name/short_name com "
                      "surrogate solto, caractere invalido: "
                      "corrija o nome do app com letras comuns)")
    if not _variantes_caixa(base, "logo/logo.png"):
        partes.append("logo/logo.png AUSENTE (a tela fica sem "
                      "logo; ponha a sua com esse nome)")
    logo = None
    for rel_real in _variantes_caixa(base, "logo/logo.png"):
        try:
            if (base / rel_real).stat().st_size > 5_000_000:
                partes.append(
                    "logo/logo.png gigante (>5 MB): reduza a "
                    "imagem (logo leve carrega rapido no celular)")
                break
            logo = (base / rel_real).read_bytes()
        except OSError:
            continue
        if hashlib.sha256(logo).hexdigest() \
                == _LOGO_EXEMPLO_SHA256:
            partes.append("logo/logo.png (logo de exemplo)")
            break
    # Caixa errada (v3.1.3): Icons/Icon-192.PNG ou Logo/LOGO.PNG
    # o app/manifest procura pelo caminho exato e da 404 no
    # GitHub, mesmo com o conteudo certo (hash confere igual).
    for rel_esperado in ["logo/logo.png"] + sorted(
            _ICONES_EXEMPLO_SHA256):
        for rel_real in _variantes_caixa(base, rel_esperado):
            if rel_real != rel_esperado:
                partes.append(
                    "%s (caixa errada: o app procura %s exato; "
                    "renomeie para %s)"
                    % (rel_real, rel_esperado, rel_esperado))
    icones_exemplo = []
    for rel_icone, hash_icone in _ICONES_EXEMPLO_SHA256.items():
        if not _variantes_caixa(base, rel_icone):
            partes.append("%s AUSENTE (icone do app instalado; "
                          "ponha o seu com esse nome/tamanho)"
                          % rel_icone)
        dados_icone = None
        for rel_real in _variantes_caixa(base, rel_icone):
            try:
                if (base / rel_real).stat().st_size > 5_000_000:
                    partes.append(
                        "%s gigante (>5 MB): reduza o icone"
                        % rel_icone)
                    break
                dados_icone = (base / rel_real).read_bytes()
            except OSError:
                continue
            if hashlib.sha256(dados_icone).hexdigest() \
                    == hash_icone:
                icones_exemplo.append(rel_icone)
                break
    if icones_exemplo:
        partes.append(
            " e ".join(icones_exemplo) +
            " (icone(s) de exemplo: trocar pelos seus com os "
            "mesmos nomes e tamanhos 192x192/512x512)")
    if not (base / "index.html").is_file():
        partes.append("index.html AUSENTE (a pagina da radio "
                      "nao abre; restaure o do pacote)")
    try:
        indice = _ler_texto_teto(base / "index.html", 1_000_000)
    except OSError:
        indice = ""
    m_titulo = re.search(r"<title>(.*?)</title>", indice,
                         re.IGNORECASE | re.DOTALL)
    if m_titulo and _eh_nome_exemplo(m_titulo.group(1)):
        partes.append("index.html (<title> de exemplo)")
    if m_titulo and (_tem_surrogate(m_titulo.group(1))
                     or re.search(
                         r"\\u[dD][89aAbB][0-9a-fA-F]{2}"
                         r"(?!\\u[dD][c-fC-F][0-9a-fA-F]{2})",
                         m_titulo.group(1))):
        partes.append("index.html (<title> com surrogate solto, "
                      "caractere invalido: corrija o titulo com "
                      "letras comuns)")
    # Ausencias fora dos 5 essenciais (v3.1.5): sem estes o
    # site publicado nao toca e o Resumo dizia "Pronto".
    essenciais = {
        "config.js": "configuracao da radio (nome, blocos, "
                     "insercoes); restaure o do pacote e "
                     "preencha os seus dados",
        "programacao.js": "eventos programados; sem ele vale "
                          "SO o modelo 07:05/07:35 NAO gravado "
                          "que a ferramenta mostra - salve a "
                          "programacao para gravar o arquivo",
        "app.js": "o player da pagina nao abre; restaure o "
                  "do pacote",
        "motor.js": "o motor da grade nao toca; restaure o "
                    "do pacote",
        "style.css": "a pagina fica sem visual; restaure o "
                     "do pacote",
        "sw.js": "o app instalado/offline nao atualiza; "
                 "restaure o do pacote",
        "grade.js": "sem grade o app nao tem o que tocar; "
                    "gere a grade na ferramenta",
    }
    for rel_essencial, motivo in essenciais.items():
        caminho_essencial = base / rel_essencial
        if caminho_essencial.is_dir() and not _eh_link(
                caminho_essencial):
            partes.append(
                "%s e uma PASTA, nao o arquivo (%s)"
                % (rel_essencial, motivo))
        elif not caminho_essencial.is_file():
            partes.append("%s AUSENTE (%s)"
                          % (rel_essencial, motivo))
        elif caminho_essencial.stat().st_size == 0:
            partes.append("%s VAZIO (0 bytes: %s)"
                          % (rel_essencial, motivo))
    # Icone/logo presente mas inutil (v3.1.5): pasta no lugar,
    # vazio ou nao-PNG nao serve, mesmo com nome certo.
    def _png_valido(rel_png):
        caminho_png = base / rel_png
        if caminho_png.is_dir() and not _eh_link(caminho_png):
            return "e uma PASTA, nao a imagem PNG"
        if not caminho_png.is_file():
            return None  # ausencia ja nomeada acima
        try:
            tamanho_png = caminho_png.stat().st_size
            # Leitura com teto (v3.2.1): acima de 2 MB a
            # estrutura NAO escapa - le cabecalho + cauda
            # e caminha os chunks da cauda; sem IDAT/CRC
            # errado em PNG gigante tambem nomeia.
            with open(caminho_png, "rb") as arq_png:
                dados = arq_png.read(2_000_001)
                if tamanho_png > 2_000_000:
                    arq_png.seek(max(0, tamanho_png - 65536))
                    cauda_png = arq_png.read()
                else:
                    cauda_png = b""
        except OSError:
            return "ilegivel"
        if len(dados) < 33 or not dados.startswith(
                b"\x89PNG\r\n\x1a\n") or dados[12:16] != b"IHDR":
            return ("nao e PNG valido (vazio/texto/outro "
                    "formato com nome .png)")
        largura = int.from_bytes(dados[16:20], "big")
        altura = int.from_bytes(dados[20:24], "big")
        if largura <= 0 or altura <= 0:
            return "PNG com dimensao invalida"
        if largura > 10000 or altura > 10000:
            return ("PNG com dimensao absurda (%dx%d: nao "
                    "carrega como logo/icone; reduza a imagem)"
                    % (largura, altura))
        if tamanho_png < 45:
            return ("PNG truncado (so o cabecalho, sem o fim "
                    "IEND: nao carrega no navegador)")
        # Estrutura de verdade (v3.2.0/v3.2.1): caminha os
        # chunks - sem IDAT (ou IDAT vazio) nao ha imagem,
        # CRC de QUALQUER chunk errado o navegador recusa,
        # IEND tem de ser o ultimo chunk (lixo depois =
        # arquivo colado). PNG gigante: caminha o comeco
        # ate o teto e confere a cauda (IEND no fim, IDAT
        # presente no comeco ou na cauda).
        import binascii as _binascii
        pos_png = 8
        tem_idat = False
        viu_iend = False
        while pos_png + 12 <= len(dados):
            tam_chunk = int.from_bytes(
                dados[pos_png:pos_png + 4], "big")
            tipo_chunk = dados[pos_png + 4:pos_png + 8]
            fim_chunk = pos_png + 12 + tam_chunk
            if fim_chunk > len(dados):
                if tamanho_png > 2_000_000 and \
                        fim_chunk <= tamanho_png:
                    # Chunk gigante legitimo alem do teto
                    # de leitura: segue pela cauda abaixo.
                    break
                return ("PNG truncado (chunk %s cortado: "
                        "nao carrega no navegador)"
                        % tipo_chunk.decode(
                            "ascii", "replace"))
            crc_lido = int.from_bytes(
                dados[pos_png + 8 + tam_chunk:fim_chunk],
                "big")
            crc_real = _binascii.crc32(
                dados[pos_png + 4:pos_png + 8 + tam_chunk]) \
                & 0xffffffff
            if crc_lido != crc_real:
                return ("PNG com CRC do chunk %s errado "
                        "(arquivo corrompido/editado na mao: "
                        "o navegador recusa)"
                        % tipo_chunk.decode(
                            "ascii", "replace"))
            if tipo_chunk == b"IDAT" and tam_chunk > 0:
                tem_idat = True
            elif tipo_chunk == b"IEND":
                viu_iend = True
                if fim_chunk != tamanho_png:
                    return ("PNG com lixo depois do fim "
                            "IEND (%d bytes a mais: arquivo "
                            "colado/corrompido)"
                            % (tamanho_png - fim_chunk))
                break
            pos_png = fim_chunk
        if tamanho_png > 2_000_000:
            if not cauda_png.rstrip().endswith(
                    b"IEND\xaeB`\x82") and \
                    b"IEND" not in cauda_png[-32:]:
                return ("PNG gigante truncado (sem o fim "
                        "IEND na cauda: nao carrega no "
                        "navegador)")
            if not tem_idat and b"IDAT" not in cauda_png:
                return ("PNG gigante sem imagem (sem IDAT "
                        "no comeco nem na cauda: presente "
                        "mas inutil)")
        else:
            if not viu_iend:
                return ("PNG truncado (sem o fim IEND: nao "
                        "carrega no navegador)")
            if not tem_idat:
                return ("PNG sem imagem (so cabecalho/IEND, "
                        "sem IDAT com dados: presente mas "
                        "inutil, nao mostra nada)")
            inutil_png = _png_estrutura_inutil(
                dados, largura, altura)
            if inutil_png:
                return inutil_png
        return (largura, altura)
    for rel_png in ["logo/logo.png"] + sorted(
            _ICONES_EXEMPLO_SHA256):
        estado_png = _png_valido(rel_png)
        if isinstance(estado_png, str):
            partes.append("%s %s: troque pela imagem PNG de "
                          "verdade com esse nome"
                          % (rel_png, estado_png))
    # Manifest: icons apontando inexistente/sem icons/tamanho
    # declarado diferente do PNG real (v3.1.5).
    if isinstance(manifesto, dict):
        icones_manifest = manifesto.get("icons")
        if not isinstance(icones_manifest, list) \
                or not icones_manifest:
            partes.append(
                "manifest.webmanifest sem lista icons (o app "
                "instalado fica sem icone; restaure a lista "
                "icons do pacote)")
        else:
            for icone in icones_manifest[:50]:
                if not isinstance(icone, dict):
                    partes.append(
                        "manifest.webmanifest icons com entrada "
                        "que nao e objeto {src, sizes} (o "
                        "navegador ignora; restaure a lista "
                        "icons do pacote)")
                    continue
                src = icone.get("src")
                if not isinstance(src, str) or not src.strip():
                    partes.append(
                        "manifest.webmanifest icons sem src de "
                        "texto (vazio/so espacos: o navegador "
                        "ignora esse icone; aponte "
                        "icons/icon-192.png e "
                        "icons/icon-512.png)")
                    continue
                rel_src = _normalizar_alvo_web(src)
                if "://" in src or src.strip().startswith(
                        "//") or src.strip().lower().startswith(
                        "data:"):
                    partes.append(
                        "manifest.webmanifest icons com src "
                        "externo %s (icone fora do projeto "
                        "pode dar 404/offline nao carrega; "
                        "ponha icons/icon-192.png e "
                        "icons/icon-512.png no projeto)"
                        % _curto(src.strip(), 80))
                    continue
                if rel_src.startswith("/"):
                    partes.append(
                        "manifest.webmanifest icons com src "
                        "absoluto %s (quebra em subpasta do "
                        "Pages; use icons/icon-192.png)"
                        % _curto(src.strip(), 80))
                    continue
                estado_src = _png_valido(rel_src)
                if estado_src is None:
                    partes.append(
                        "manifest.webmanifest icons aponta %s "
                        "INEXISTENTE (404 no app instalado; "
                        "ponha o arquivo ou corrija o src)"
                        % _curto(rel_src, 120))
                elif isinstance(estado_src, tuple):
                    tamanhos = str(icone.get("sizes") or "")
                    esperado = "%dx%d" % estado_src
                    if tamanhos and esperado not in tamanhos \
                            and "any" not in tamanhos:
                        partes.append(
                            "manifest.webmanifest icons %s "
                            "declara sizes %s mas o PNG real e "
                            "%s (corrija o sizes ou o arquivo)"
                            % (_curto(rel_src, 80),
                               _curto(tamanhos, 40), esperado))
    # Index presente mas inutil / slides/.nojekyll ausentes /
    # extra em .github (v3.1.6): site que nao toca nao pode
    # sair como "Pronto" no Resumo.
    if (base / "index.html").is_file():
        # Comentario nao conta (v3.1.7): nome de script so em
        # <!-- --> ou em caminho errado nao carrega nada.
        indice_util = re.sub(r"<!--.*?-->", "", indice,
                             flags=re.DOTALL)
        # Template/noscript nao executa (v3.2.0): script so
        # dentro deles esta presente mas inutil.
        indice_util = re.sub(
            r"<(template|noscript)\b[^>]*>.*?</\1\s*>", "",
            indice_util, flags=re.DOTALL | re.IGNORECASE)
        # btnPlay/script dentro de string de script nao e
        # elemento nem carrega nada (v3.2.1): remove o
        # CONTEUDO dos scripts inline antes de procurar.
        indice_sem_script = re.sub(
            r"(<script\b[^>]*>).*?(</script\s*>)",
            r"\1\2", indice_util,
            flags=re.DOTALL | re.IGNORECASE)
        carregados = set()
        ordem_scripts = []
        defer_scripts = []
        for m_tag in re.finditer(
                r"<(script|link)\b([^>]*)>",
                indice_sem_script, re.IGNORECASE):
            tag_nome = m_tag.group(1).lower()
            attrs_tag = m_tag.group(2)
            # Atributo com/sem aspas (v3.2.2): src=app.js e
            # HTML valido e carrega; %2E/?v= resolvem igual
            # ao navegador (_normalizar_alvo_web).
            tipo_attr = _attr_html(attrs_tag, "type")
            if tag_nome == "script" and tipo_attr is not None \
                    and tipo_attr.strip().lower() not in (
                        "text/javascript",
                        "application/javascript", "module", ""):
                continue  # type errado: navegador nao executa
            if tag_nome == "link":
                # rel=icon/manifest NAO carrega CSS (v3.2.2):
                # style.css so conta com rel=stylesheet.
                rel_attr = (_attr_html(attrs_tag, "rel")
                            or "").lower().split()
                if "stylesheet" not in rel_attr:
                    continue
                if "alternate" in rel_attr:
                    continue  # alternate nao aplica sozinho
            alvo_bruto = _attr_html(
                attrs_tag, "src" if tag_nome == "script"
                else "href")
            if not alvo_bruto:
                continue
            alvo_attr = _normalizar_alvo_web(alvo_bruto)
            # Caixa exata e caminho relativo: APP.JS da 404
            # no GitHub e /app.js quebra em subpasta do
            # Pages - nenhum dos dois conta como carregado.
            carregados.add(alvo_attr)
            if tag_nome == "script":
                ordem_scripts.append(alvo_attr)
                if re.search(r"(?<![-\w])async(?![-\w])",
                             attrs_tag, re.IGNORECASE):
                    ordem_scripts.append(
                        alvo_attr + " (async)")
                if re.search(r"(?<![-\w])defer(?![-\w])",
                             attrs_tag, re.IGNORECASE):
                    defer_scripts.append(alvo_attr)
        faltam_index = [rel for rel in (
            "config.js", "grade.js", "programacao.js",
            "motor.js", "app.js", "style.css")
            if rel not in carregados]
        # btnPlay de verdade (v3.2.2): disabled/hidden/
        # display:none/visibility:hidden/input type=hidden
        # e botao presente mas inutil - ouvinte nao clica.
        m_play = re.search(
            r"<([a-zA-Z][\w-]*)\b([^>]*?(?<![-\w])id\s*=\s*"
            r"(?:\"btnPlay\"|'btnPlay'|btnPlay(?=[\s>]))"
            r"[^>]*)>", indice_sem_script)
        tem_play = bool(m_play)
        play_inutil = None
        if m_play:
            tag_play = m_play.group(1).lower()
            attrs_play = m_play.group(2)
            estilo_play = (_attr_html(attrs_play, "style")
                           or "").lower().replace(" ", "")
            if re.search(r"(?<![-\w])disabled(?![-\w])",
                         attrs_play, re.IGNORECASE):
                play_inutil = "disabled (desativado)"
            elif re.search(r"(?<![-\w])hidden(?![-\w])",
                           attrs_play, re.IGNORECASE):
                play_inutil = "hidden (escondido)"
            elif "display:none" in estilo_play:
                play_inutil = "style display:none"
            elif "visibility:hidden" in estilo_play:
                play_inutil = "style visibility:hidden"
            elif tag_play == "input" and (
                    _attr_html(attrs_play, "type") or ""
                    ).strip().lower() == "hidden":
                play_inutil = "input type=hidden"
            else:
                # display:none no style.css p/ #btnPlay ou
                # classe do botao tambem esconde (v3.2.2).
                try:
                    css_txt = _ler_texto_teto(
                        base / "style.css", 1_000_000)
                except OSError:
                    css_txt = ""
                css_limpo = re.sub(r"/\*.*?\*/", "", css_txt,
                                   flags=re.DOTALL)
                classes_play = (_attr_html(attrs_play,
                                           "class")
                                or "").split()
                seletores_play = ["#btnPlay"] + [
                    "." + c for c in classes_play]
                for m_regra in re.finditer(
                        r"([^{}]+)\{([^{}]*)\}", css_limpo):
                    seletor_regra = m_regra.group(1)
                    corpo_regra = m_regra.group(2).lower() \
                        .replace(" ", "")
                    # Seletor EXATO: .btn-play[hidden] e
                    # condicional (so esconde com hidden),
                    # nao conta; #btnPlay/.classe puros sim.
                    seletores_regra = [
                        parte.strip() for parte in
                        seletor_regra.split(",")]
                    if ("display:none" in corpo_regra
                            or "visibility:hidden"
                            in corpo_regra) and any(
                                sel in seletores_regra
                                for sel in seletores_play):
                        play_inutil = (
                            "escondido no style.css "
                            "(display/visibility)")
                        break
        if play_inutil:
            partes.append(
                "index.html botao play (id btnPlay) presente "
                "mas INUTIL (%s: ouvinte nao consegue clicar; "
                "restaure o botao do pacote)" % play_inutil)
        # Ordem dos scripts (v3.2.1): config/grade/
        # programacao/motor antes do app; app antes deles
        # (ou async) quebra a pagina mesmo com todos
        # presentes. defer em todos mantem a ordem; app
        # sem defer com dependencia defer executa antes.
        ordem_esperada = ["config.js", "grade.js",
                          "programacao.js", "motor.js",
                          "app.js"]
        posicoes_ordem = [
            ordem_scripts.index(rel_ordem)
            if rel_ordem in ordem_scripts else None
            for rel_ordem in ordem_esperada]
        ordem_errada = (
            any(item.endswith(" (async)")
                for item in ordem_scripts)
            or ("app.js" not in defer_scripts
                and any(rel_ordem in defer_scripts
                        for rel_ordem in ordem_esperada[:-1]))
            or (all(pos is not None
                    for pos in posicoes_ordem)
                and posicoes_ordem != sorted(posicoes_ordem)))
        if ordem_errada and not faltam_index:
            partes.append(
                "index.html com scripts fora de ordem/async "
                "(%s: o app precisa de config/grade/"
                "programacao/motor ANTES dele, sem async; "
                "restaure a ordem do pacote)"
                % ", ".join(ordem_scripts))
        if not indice.strip() or faltam_index or not tem_play:
            partes.append(
                "index.html presente mas INUTIL (%snao carrega "
                "%s%s: a pagina nao toca; restaure o "
                "index.html do pacote)"
                % ("VAZIO (0 bytes), " if not indice.strip()
                   else "",
                   ", ".join(faltam_index) or "os scripts",
                   "" if tem_play
                   else " nem tem o botao play (id btnPlay)"))
    # Conteudo presente-mas-inutil (v3.2.2): app so
    # comentario, motor texto puro, grade {} sem musica,
    # config/programacao sem a atribuicao - arquivo existe
    # e carrega, mas a pagina nao toca.
    for rel_js, marcador, rotulo_js in (
            ("app.js", "btnPlay", "player"),
            ("motor.js", "RADIO_MOTOR", "motor da grade"),
            ("config.js", "RADIO_CONFIG", "configuracao"),
            ("programacao.js", "RADIO_PROGRAMACAO",
             "eventos")):
        caminho_js = base / rel_js
        if caminho_js.is_file() and \
                caminho_js.stat().st_size > 0:
            try:
                texto_js = _ler_texto_teto(
                    caminho_js, 2_000_000)
            except OSError:
                texto_js = ""
            if _js_sem_codigo(texto_js):
                partes.append(
                    "%s presente mas INUTIL (so comentario/"
                    "espaco: %s nao existe; restaure o do "
                    "pacote)" % (rel_js, rotulo_js))
            elif marcador not in texto_js:
                partes.append(
                    "%s presente mas INUTIL (sem %s: nao e o "
                    "%s do pacote/texto puro; restaure o do "
                    "pacote)" % (rel_js, marcador, rotulo_js))
    caminho_grade = base / "grade.js"
    if caminho_grade.is_file() and \
            caminho_grade.stat().st_size > 0:
        try:
            texto_grade = _ler_texto_teto(
                caminho_grade, 4_000_000)
        except OSError:
            texto_grade = ""
        if "RADIO_GRADE" not in texto_grade:
            partes.append(
                "grade.js presente mas INUTIL (sem "
                "RADIO_GRADE: app nao tem grade; gere a "
                "grade na ferramenta)")
        elif not re.search(
                r'"arquivo"\s*:\s*"[^"]+\.mp3"',
                texto_grade, re.IGNORECASE):
            partes.append(
                "grade.js presente mas INUTIL (grade vazia/"
                "{} sem nenhuma musica .mp3: app nao tem o "
                "que tocar; coloque MP3 nas pastas e gere "
                "a grade)")
    if not (base / "slides").is_dir():
        partes.append(
            "slides/ AUSENTE (sem slides na tela; restaure a "
            "pasta slides/ do pacote ou crie com imagens)")
    elif not any(f.is_file() and f.suffix.lower() in (
            ".png", ".jpg", ".jpeg", ".webp", ".gif")
            for f in (base / "slides").iterdir()):
        partes.append(
            "slides/ sem imagem (png/jpg/webp/gif: a tela "
            "fica sem slide; ponha imagens ou restaure os "
            "slides do pacote)")
    if not (base / ".nojekyll").is_file():
        partes.append(
            ".nojekyll AUSENTE na raiz (o Pages pode "
            "processar/ignorar arquivo do app; crie o arquivo "
            "vazio .nojekyll do pacote - oculto no Windows, "
            "ligue Itens ocultos)")
    github = base / ".github"
    if github.is_dir() and not _eh_link(github):
        extras_github = []
        for raiz_gh, _dirs_gh, arquivos_gh in os.walk(github):
            for nome_gh in arquivos_gh:
                rel_gh = (Path(raiz_gh) / nome_gh).relative_to(
                    base).as_posix()
                if rel_gh != ".github/workflows/gerar-grade.yml":
                    extras_github.append(rel_gh)
        if extras_github:
            partes.append(
                "arquivo extra em .github/ (%s%s: so "
                ".github/workflows/gerar-grade.yml sobe; o "
                "extra nao sobe pelo git add -A nem roda no "
                "GitHub - apague ou mova para fora do projeto)"
                % (", ".join(sorted(extras_github)[:4]),
                   "; e mais %d" % (len(extras_github) - 4)
                   if len(extras_github) > 4 else ""))
    if not partes:
        return []
    if all("exemplo" in parte for parte in partes):
        return ["ainda de exemplo: " + "; ".join(partes) +
                " - troque pelos seus antes de divulgar."]
    return ["conferir antes de divulgar: " + "; ".join(partes) +
            " - corrija/troque pelos seus."]


def _avisos_surrogate_config(texto):
    """Aviso de surrogate solto em texto do config (v3.1.3).

    \\ud83d sem par em nome/slogan/titulo/alt/musica/evento: o
    parser declara incerteza; este aviso nomeia o campo perto
    do escape quando identificavel, sem afirmar o resto."""
    avisos = []
    padrao = re.compile(
        r"\\u([dD][89aAbB][0-9a-fA-F]{2})"
        r"(?!\\u[dD][c-fC-F][0-9a-fA-F]{2})"
        r"|(?<!\\u[dD][89aAbB][0-9a-fA-F]{2})"
        r"\\u([dD][c-fC-F][0-9a-fA-F]{2})"
        r"|\\u\{([dD][89a-fA-F][0-9a-fA-F]{2})\}")
    for m in padrao.finditer(texto):
        codigo = next(g for g in m.groups() if g)
        antes = texto[max(0, m.start() - 120):m.start()]
        campos = re.findall(
            r"(nome|slogan|titulo|alt|musica|evento|pasta|arquivo)"
            r"\s*:", antes)
        campo = campos[-1] if campos else "texto"
        avisos.append(
            "config.js: campo %s com surrogate solto "
            "(\\u%s, caractere invalido): o app troca por "
            "caractere de substituicao e o Resumo nao afirma "
            "as regras; corrija %s com letras comuns/emoji "
            "inteiro." % (campo, codigo.lower(), campo))
        if len(avisos) >= 3:
            break
    return avisos


def _config_objeto_literal(texto):
    """(estado, config, avisos): ok|incerto|ausente.

    Objeto RADIO_CONFIG lido sem executar JS, mesma whitelist
    para insercoesAutomaticas e fusoRadio (v3.1.6: o Resumo
    declarava fuso por regex e divergia do motor/app em
    comentario antes, duplicada, espacos, template,
    concatenacao, minusculo e offset).

    Whitelist da forma inteira + fail-closed TOTAL (v3.0.5/6): so
    afirma se for exatamente (diretivas string no prologo, ex.:
    "use strict"; "use strict";)? (window.|self.|globalThis.|
    this.|var)? RADIO_CONFIG = {literal puro}; e nada mais, sem
    nenhuma ocorrencia impura em lugar nenhum (mesmo sobrescrita
    por duplicada). Diretiva so e "use strict" na grafia exata;
    octal legado (string \\143, numero 010) le igual ao navegador
    em sloppy, mas com "use strict" e SyntaxError la = incerto
    aqui. vinheta_pior = pior bloco aplicavel (saturacao)."""
    if len(texto) > TETO_CONFIG_CHARS:
        return "incerto", None, [
            "config.js: nao consegui ler com certeza o "
            "config.js - acima do teto de leitura do Resumo "
            "(%d caracteres; teto TETO_CONFIG_CHARS). O Resumo "
            "nao afirma quais regras valem; vale o que o app "
            "mostra no console. Enxugue o config.js (campo "
            "gigante) e gere de novo." % TETO_CONFIG_CHARS]
    try:
        brutos = _js_tokenizar(texto)
    except _JSTetoErro as erro_teto:
        return "incerto", None, [str(erro_teto)]
    except (_JSErro, RecursionError, ValueError):
        return ("incerto", None,
                _avisos_surrogate_config(texto))
    legado = bool(getattr(brutos, "legado_octal", False))
    tem_ide = bool(getattr(brutos, "tem_ide", False))
    tem_incerto = bool(getattr(brutos, "tem_incerto", False))
    brutos = [tok for tok in brutos if tok[0] != "fim"]
    # Prologo de diretivas: strings iniciais terminadas por ; ou
    # quebra de linha (ASI). String colada em token na mesma
    # linha sem ; e SyntaxError no navegador = incerto.
    pos = 0
    estrito = False
    while True:
        while pos < len(brutos) and brutos[pos][0] == "nl":
            pos += 1
        if pos >= len(brutos) or brutos[pos][0] != "str":
            break
        seguinte = brutos[pos + 1] if pos + 1 < len(brutos) else None
        if seguinte is not None and seguinte[0] != "nl" \
                and seguinte != ("pont", ";"):
            return "incerto", None, []
        if getattr(brutos[pos][1], "exata_use_strict", False):
            estrito = True
        pos += 1
        if pos < len(brutos) and brutos[pos] == ("pont", ";"):
            pos += 1
    if estrito and legado:
        return "incerto", None, []
    tokens = [tok for tok in brutos[pos:] if tok[0] != "nl"]
    if tem_incerto:
        return "incerto", None, []
    # Keyword escapada em qualquer posicao fora de chave de
    # objeto = incerteza (v3.0.8): th\u0069s./tru\u0065/v\u0061r
    # sao SyntaxError no navegador, o config nem carrega e o app
    # roda no padrao - Resumo nao afirma regra desse arquivo.
    for idx_tok, tok in enumerate(tokens) \
            if tem_ide else ():
        if tok[0] == "ide" and tok[1] in _JS_KEYWORDS:
            anterior = tokens[idx_tok - 1] if idx_tok else None
            seguinte = tokens[idx_tok + 1] \
                if idx_tok + 1 < len(tokens) else None
            chave_objeto = anterior in (("pont", "{"), ("pont", ",")) \
                and seguinte == ("pont", ":")
            if not chave_objeto:
                return "incerto", None, []
    pos = 0
    while pos < len(tokens) and tokens[pos] == ("pont", ";"):
        pos += 1
    if pos >= len(tokens):
        return "ausente", None, []
    prefixo = False
    if tokens[pos] == ("id", "var"):
        prefixo = True
        pos += 1
    elif (pos + 1 < len(tokens) and tokens[pos][0] in ("id", "ide")
            and tokens[pos][1] in ("window", "self", "globalThis",
                                   "this")
            and tokens[pos + 1] == ("pont", ".")):
        prefixo = True
        pos += 2
    if estrito and not prefixo:
        return "incerto", None, []
    if not (pos + 2 < len(tokens)
            and tokens[pos][0] in ("id", "ide")
            and tokens[pos][1] == "RADIO_CONFIG"
            and tokens[pos + 1] == ("pont", "=")
            and tokens[pos + 2] == ("pont", "{")):
        return "incerto", None, []
    parser = _JSParser(tokens + [("fim", None)])
    parser.pos = pos + 2
    try:
        config = parser.valor()
    except _JSTetoErro as erro_teto:
        return "incerto", None, [str(erro_teto)]
    except (_JSErro, RecursionError, ValueError):
        return ("incerto", None,
                _avisos_surrogate_config(texto))
    resto = [tok for tok in tokens[parser.pos:]
             if tok != ("pont", ";")]
    if resto or parser.impuro:
        return "incerto", None, []
    if not isinstance(config, _JSObjeto) or not _js_puro(config):
        return "incerto", None, []
    return "ok", config, []


def _config_insercoes_brutas(texto):
    """(estado, valor, (vinheta_pior, fonte), avisos): ausente|ok|
    incerto|nao-lista, sobre _config_objeto_literal."""
    estado_obj, config, avisos_obj = _config_objeto_literal(texto)
    if estado_obj != "ok":
        return estado_obj, None, (3, "config geral"), avisos_obj
    avisos_exemplo = []
    vinheta_info = _pior_vinheta(config, avisos_exemplo)
    # Tetos iguais ao app/motor (v3.0.9), avisando nomeando.
    _blocos_brutos = config.get("blocos")
    if isinstance(_blocos_brutos, list) and \
            len(_blocos_brutos) > BLOCOS_MAX:
        avisos_exemplo.append(
            "config.blocos: lista de ate %d blocos (%d no config; "
            "valem os primeiros %d, o resto e ignorado igual ao "
            "app/motor)." % (BLOCOS_MAX, len(_blocos_brutos),
                             BLOCOS_MAX))
    _regras_brutas = config.get("insercoesAutomaticas")
    if isinstance(_regras_brutas, list) and \
            len(_regras_brutas) > INSERCOES_MAX:
        avisos_exemplo.append(
            "config.insercoesAutomaticas: lista de ate %d regras "
            "(%d no config; valem as primeiras %d, o resto e "
            "ignorado igual ao app/motor)."
            % (INSERCOES_MAX, len(_regras_brutas), INSERCOES_MAX))
    if _eh_nome_exemplo(config.get("nome")):
        avisos_exemplo.append(
            "config.js ainda com nome de exemplo %s: troque "
            "nome, slogan e redes pelos seus antes de divulgar."
            % _repr_curto(config.get("nome")))
    if "insercoesAutomaticas" not in config:
        return "ausente", None, vinheta_info, avisos_exemplo
    valor = config["insercoesAutomaticas"]
    if isinstance(valor, _JSUndefined):
        return "ausente", None, vinheta_info, avisos_exemplo
    if not isinstance(valor, list):
        return "nao-lista", valor, vinheta_info, avisos_exemplo
    return "ok", valor, vinheta_info, avisos_exemplo


def _js_trim(texto):
    """trim igual ao JS: WhiteSpace + LineTerminator (FEFF sim,
    \x85/\x1c nao - o strip do Python tiraria os tres e o Resumo
    afirmaria pasta que o motor nao acha)."""
    return texto.strip(" \t\v\f\n\r\u00a0\ufeff\u2028\u2029"
                       "\u1680\u2000\u2001\u2002\u2003\u2004"
                       "\u2005\u2006\u2007\u2008\u2009\u200a"
                       "\u202f\u205f\u3000")


def _aviso_vinheta_intensa(vinheta_a_cada, vinheta_fonte):
    """Vinheta a cada 1 avisa intensa sempre (igual ao app),
    mesmo sem lista de insercoes no config."""
    if vinheta_a_cada != 1:
        return []
    return ["vinhetaACada: vinheta a cada 1 musica no pior bloco "
            "aplicavel (%s) e cadencia intensa; alterna com "
            "insercoes pela alternancia justa, mas confira se e "
            "isso mesmo (igual ao app)." % vinheta_fonte]


def _curto(texto, teto=200):
    """Texto p/ aviso/linha do Resumo com teto (v3.1.0): nome
    normal sai inteiro; pasta/campo gigante nao inunda o texto.
    Surrogate solto sai escapado (v3.1.1), sem crashar o aviso."""
    texto = _nome_seguro(texto)
    if len(texto) <= teto:
        return texto
    return texto[:teto] + "...(cortado, %d caracteres)" % len(texto)


def _repr_curto(valor):
    """repr com teto sem montar repr gigante (lista/objeto/texto
    enorme de regra ilegivel nao trava nem inunda o Resumo)."""
    if isinstance(valor, str):
        return repr(_curto(valor))
    if isinstance(valor, list):
        return "<lista com %d itens>" % len(valor)
    if isinstance(valor, dict):
        return "<objeto com %d chaves>" % len(valor)
    return _curto(repr(valor))


FUSO_RADIO_PADRAO = "America/Fortaleza"

# Fusos aceitos pelo Intl do navegador (v3.1.7):
# canonicos de Intl.supportedValuesOf('timeZone')
# + aliases que o Intl resolve (Brazil/East,
# US/Eastern...), chave minuscula -> nome que o
# motor usa. Sem isto o Resumo afirmava Fortaleza
# tocando outro fuso.
_FUSOS_INTL = {
    'africa/abidjan': 'Africa/Abidjan', 'africa/accra': 'Africa/Accra', 'africa/addis_ababa': 'Africa/Addis_Ababa',
    'africa/algiers': 'Africa/Algiers', 'africa/asmera': 'Africa/Asmera', 'africa/bamako': 'Africa/Bamako',
    'africa/bangui': 'Africa/Bangui', 'africa/banjul': 'Africa/Banjul', 'africa/bissau': 'Africa/Bissau',
    'africa/blantyre': 'Africa/Blantyre', 'africa/brazzaville': 'Africa/Brazzaville', 'africa/bujumbura': 'Africa/Bujumbura',
    'africa/cairo': 'Africa/Cairo', 'africa/casablanca': 'Africa/Casablanca', 'africa/ceuta': 'Africa/Ceuta',
    'africa/conakry': 'Africa/Conakry', 'africa/dakar': 'Africa/Dakar', 'africa/dar_es_salaam': 'Africa/Dar_es_Salaam',
    'africa/djibouti': 'Africa/Djibouti', 'africa/douala': 'Africa/Douala', 'africa/el_aaiun': 'Africa/El_Aaiun',
    'africa/freetown': 'Africa/Freetown', 'africa/gaborone': 'Africa/Gaborone', 'africa/harare': 'Africa/Harare',
    'africa/johannesburg': 'Africa/Johannesburg', 'africa/juba': 'Africa/Juba', 'africa/kampala': 'Africa/Kampala',
    'africa/khartoum': 'Africa/Khartoum', 'africa/kigali': 'Africa/Kigali', 'africa/kinshasa': 'Africa/Kinshasa',
    'africa/lagos': 'Africa/Lagos', 'africa/libreville': 'Africa/Libreville', 'africa/lome': 'Africa/Lome',
    'africa/luanda': 'Africa/Luanda', 'africa/lubumbashi': 'Africa/Lubumbashi', 'africa/lusaka': 'Africa/Lusaka',
    'africa/malabo': 'Africa/Malabo', 'africa/maputo': 'Africa/Maputo', 'africa/maseru': 'Africa/Maseru',
    'africa/mbabane': 'Africa/Mbabane', 'africa/mogadishu': 'Africa/Mogadishu', 'africa/monrovia': 'Africa/Monrovia',
    'africa/nairobi': 'Africa/Nairobi', 'africa/ndjamena': 'Africa/Ndjamena', 'africa/niamey': 'Africa/Niamey',
    'africa/nouakchott': 'Africa/Nouakchott', 'africa/ouagadougou': 'Africa/Ouagadougou', 'africa/porto-novo': 'Africa/Porto-Novo',
    'africa/sao_tome': 'Africa/Sao_Tome', 'africa/tripoli': 'Africa/Tripoli', 'africa/tunis': 'Africa/Tunis',
    'africa/windhoek': 'Africa/Windhoek', 'america/adak': 'America/Adak', 'america/anchorage': 'America/Anchorage',
    'america/anguilla': 'America/Anguilla', 'america/antigua': 'America/Antigua', 'america/araguaina': 'America/Araguaina',
    'america/argentina/la_rioja': 'America/Argentina/La_Rioja', 'america/argentina/rio_gallegos': 'America/Argentina/Rio_Gallegos', 'america/argentina/salta': 'America/Argentina/Salta',
    'america/argentina/san_juan': 'America/Argentina/San_Juan', 'america/argentina/san_luis': 'America/Argentina/San_Luis', 'america/argentina/tucuman': 'America/Argentina/Tucuman',
    'america/argentina/ushuaia': 'America/Argentina/Ushuaia', 'america/aruba': 'America/Aruba', 'america/asuncion': 'America/Asuncion',
    'america/bahia': 'America/Bahia', 'america/bahia_banderas': 'America/Bahia_Banderas', 'america/barbados': 'America/Barbados',
    'america/belem': 'America/Belem', 'america/belize': 'America/Belize', 'america/blanc-sablon': 'America/Blanc-Sablon',
    'america/boa_vista': 'America/Boa_Vista', 'america/bogota': 'America/Bogota', 'america/boise': 'America/Boise',
    'america/buenos_aires': 'America/Buenos_Aires', 'america/cambridge_bay': 'America/Cambridge_Bay', 'america/campo_grande': 'America/Campo_Grande',
    'america/cancun': 'America/Cancun', 'america/caracas': 'America/Caracas', 'america/catamarca': 'America/Catamarca',
    'america/cayenne': 'America/Cayenne', 'america/cayman': 'America/Cayman', 'america/chicago': 'America/Chicago',
    'america/chihuahua': 'America/Chihuahua', 'america/ciudad_juarez': 'America/Ciudad_Juarez', 'america/coral_harbour': 'America/Coral_Harbour',
    'america/cordoba': 'America/Cordoba', 'america/costa_rica': 'America/Costa_Rica', 'america/coyhaique': 'America/Coyhaique',
    'america/creston': 'America/Creston', 'america/cuiaba': 'America/Cuiaba', 'america/curacao': 'America/Curacao',
    'america/danmarkshavn': 'America/Danmarkshavn', 'america/dawson': 'America/Dawson', 'america/dawson_creek': 'America/Dawson_Creek',
    'america/denver': 'America/Denver', 'america/detroit': 'America/Detroit', 'america/dominica': 'America/Dominica',
    'america/edmonton': 'America/Edmonton', 'america/eirunepe': 'America/Eirunepe', 'america/el_salvador': 'America/El_Salvador',
    'america/fort_nelson': 'America/Fort_Nelson', 'america/fortaleza': 'America/Fortaleza', 'america/glace_bay': 'America/Glace_Bay',
    'america/godthab': 'America/Godthab', 'america/goose_bay': 'America/Goose_Bay', 'america/grand_turk': 'America/Grand_Turk',
    'america/grenada': 'America/Grenada', 'america/guadeloupe': 'America/Guadeloupe', 'america/guatemala': 'America/Guatemala',
    'america/guayaquil': 'America/Guayaquil', 'america/guyana': 'America/Guyana', 'america/halifax': 'America/Halifax',
    'america/havana': 'America/Havana', 'america/hermosillo': 'America/Hermosillo', 'america/indiana/knox': 'America/Indiana/Knox',
    'america/indiana/marengo': 'America/Indiana/Marengo', 'america/indiana/petersburg': 'America/Indiana/Petersburg', 'america/indiana/tell_city': 'America/Indiana/Tell_City',
    'america/indiana/vevay': 'America/Indiana/Vevay', 'america/indiana/vincennes': 'America/Indiana/Vincennes', 'america/indiana/winamac': 'America/Indiana/Winamac',
    'america/indianapolis': 'America/Indianapolis', 'america/inuvik': 'America/Inuvik', 'america/iqaluit': 'America/Iqaluit',
    'america/jamaica': 'America/Jamaica', 'america/jujuy': 'America/Jujuy', 'america/juneau': 'America/Juneau',
    'america/kentucky/monticello': 'America/Kentucky/Monticello', 'america/kralendijk': 'America/Kralendijk', 'america/la_paz': 'America/La_Paz',
    'america/lima': 'America/Lima', 'america/los_angeles': 'America/Los_Angeles', 'america/louisville': 'America/Louisville',
    'america/lower_princes': 'America/Lower_Princes', 'america/maceio': 'America/Maceio', 'america/managua': 'America/Managua',
    'america/manaus': 'America/Manaus', 'america/marigot': 'America/Marigot', 'america/martinique': 'America/Martinique',
    'america/matamoros': 'America/Matamoros', 'america/mazatlan': 'America/Mazatlan', 'america/mendoza': 'America/Mendoza',
    'america/menominee': 'America/Menominee', 'america/merida': 'America/Merida', 'america/metlakatla': 'America/Metlakatla',
    'america/mexico_city': 'America/Mexico_City', 'america/miquelon': 'America/Miquelon', 'america/moncton': 'America/Moncton',
    'america/monterrey': 'America/Monterrey', 'america/montevideo': 'America/Montevideo', 'america/montserrat': 'America/Montserrat',
    'america/nassau': 'America/Nassau', 'america/new_york': 'America/New_York', 'america/nome': 'America/Nome',
    'america/noronha': 'America/Noronha', 'america/north_dakota/beulah': 'America/North_Dakota/Beulah', 'america/north_dakota/center': 'America/North_Dakota/Center',
    'america/north_dakota/new_salem': 'America/North_Dakota/New_Salem', 'america/ojinaga': 'America/Ojinaga', 'america/panama': 'America/Panama',
    'america/paramaribo': 'America/Paramaribo', 'america/phoenix': 'America/Phoenix', 'america/port-au-prince': 'America/Port-au-Prince',
    'america/port_of_spain': 'America/Port_of_Spain', 'america/porto_velho': 'America/Porto_Velho', 'america/puerto_rico': 'America/Puerto_Rico',
    'america/punta_arenas': 'America/Punta_Arenas', 'america/rankin_inlet': 'America/Rankin_Inlet', 'america/recife': 'America/Recife',
    'america/regina': 'America/Regina', 'america/resolute': 'America/Resolute', 'america/rio_branco': 'America/Rio_Branco',
    'america/santarem': 'America/Santarem', 'america/santiago': 'America/Santiago', 'america/santo_domingo': 'America/Santo_Domingo',
    'america/sao_paulo': 'America/Sao_Paulo', 'america/scoresbysund': 'America/Scoresbysund', 'america/sitka': 'America/Sitka',
    'america/st_barthelemy': 'America/St_Barthelemy', 'america/st_johns': 'America/St_Johns', 'america/st_kitts': 'America/St_Kitts',
    'america/st_lucia': 'America/St_Lucia', 'america/st_thomas': 'America/St_Thomas', 'america/st_vincent': 'America/St_Vincent',
    'america/swift_current': 'America/Swift_Current', 'america/tegucigalpa': 'America/Tegucigalpa', 'america/thule': 'America/Thule',
    'america/tijuana': 'America/Tijuana', 'america/toronto': 'America/Toronto', 'america/tortola': 'America/Tortola',
    'america/vancouver': 'America/Vancouver', 'america/whitehorse': 'America/Whitehorse', 'america/winnipeg': 'America/Winnipeg',
    'america/yakutat': 'America/Yakutat', 'antarctica/casey': 'Antarctica/Casey', 'antarctica/davis': 'Antarctica/Davis',
    'antarctica/dumontdurville': 'Antarctica/DumontDUrville', 'antarctica/macquarie': 'Antarctica/Macquarie', 'antarctica/mawson': 'Antarctica/Mawson',
    'antarctica/mcmurdo': 'Antarctica/McMurdo', 'antarctica/palmer': 'Antarctica/Palmer', 'antarctica/rothera': 'Antarctica/Rothera',
    'antarctica/syowa': 'Antarctica/Syowa', 'antarctica/troll': 'Antarctica/Troll', 'antarctica/vostok': 'Antarctica/Vostok',
    'arctic/longyearbyen': 'Arctic/Longyearbyen', 'asia/aden': 'Asia/Aden', 'asia/almaty': 'Asia/Almaty',
    'asia/amman': 'Asia/Amman', 'asia/anadyr': 'Asia/Anadyr', 'asia/aqtau': 'Asia/Aqtau',
    'asia/aqtobe': 'Asia/Aqtobe', 'asia/ashgabat': 'Asia/Ashgabat', 'asia/atyrau': 'Asia/Atyrau',
    'asia/baghdad': 'Asia/Baghdad', 'asia/bahrain': 'Asia/Bahrain', 'asia/baku': 'Asia/Baku',
    'asia/bangkok': 'Asia/Bangkok', 'asia/barnaul': 'Asia/Barnaul', 'asia/beirut': 'Asia/Beirut',
    'asia/bishkek': 'Asia/Bishkek', 'asia/brunei': 'Asia/Brunei', 'asia/calcutta': 'Asia/Calcutta',
    'asia/chita': 'Asia/Chita', 'asia/colombo': 'Asia/Colombo', 'asia/damascus': 'Asia/Damascus',
    'asia/dhaka': 'Asia/Dhaka', 'asia/dili': 'Asia/Dili', 'asia/dubai': 'Asia/Dubai',
    'asia/dushanbe': 'Asia/Dushanbe', 'asia/famagusta': 'Asia/Famagusta', 'asia/gaza': 'Asia/Gaza',
    'asia/hebron': 'Asia/Hebron', 'asia/hong_kong': 'Asia/Hong_Kong', 'asia/hovd': 'Asia/Hovd',
    'asia/irkutsk': 'Asia/Irkutsk', 'asia/jakarta': 'Asia/Jakarta', 'asia/jayapura': 'Asia/Jayapura',
    'asia/jerusalem': 'Asia/Jerusalem', 'asia/kabul': 'Asia/Kabul', 'asia/kamchatka': 'Asia/Kamchatka',
    'asia/karachi': 'Asia/Karachi', 'asia/katmandu': 'Asia/Katmandu', 'asia/khandyga': 'Asia/Khandyga',
    'asia/krasnoyarsk': 'Asia/Krasnoyarsk', 'asia/kuala_lumpur': 'Asia/Kuala_Lumpur', 'asia/kuching': 'Asia/Kuching',
    'asia/kuwait': 'Asia/Kuwait', 'asia/macau': 'Asia/Macau', 'asia/magadan': 'Asia/Magadan',
    'asia/makassar': 'Asia/Makassar', 'asia/manila': 'Asia/Manila', 'asia/muscat': 'Asia/Muscat',
    'asia/nicosia': 'Asia/Nicosia', 'asia/novokuznetsk': 'Asia/Novokuznetsk', 'asia/novosibirsk': 'Asia/Novosibirsk',
    'asia/omsk': 'Asia/Omsk', 'asia/oral': 'Asia/Oral', 'asia/phnom_penh': 'Asia/Phnom_Penh',
    'asia/pontianak': 'Asia/Pontianak', 'asia/pyongyang': 'Asia/Pyongyang', 'asia/qatar': 'Asia/Qatar',
    'asia/qostanay': 'Asia/Qostanay', 'asia/qyzylorda': 'Asia/Qyzylorda', 'asia/rangoon': 'Asia/Rangoon',
    'asia/riyadh': 'Asia/Riyadh', 'asia/saigon': 'Asia/Saigon', 'asia/sakhalin': 'Asia/Sakhalin',
    'asia/samarkand': 'Asia/Samarkand', 'asia/seoul': 'Asia/Seoul', 'asia/shanghai': 'Asia/Shanghai',
    'asia/singapore': 'Asia/Singapore', 'asia/srednekolymsk': 'Asia/Srednekolymsk', 'asia/taipei': 'Asia/Taipei',
    'asia/tashkent': 'Asia/Tashkent', 'asia/tbilisi': 'Asia/Tbilisi', 'asia/tehran': 'Asia/Tehran',
    'asia/thimphu': 'Asia/Thimphu', 'asia/tokyo': 'Asia/Tokyo', 'asia/tomsk': 'Asia/Tomsk',
    'asia/ulaanbaatar': 'Asia/Ulaanbaatar', 'asia/urumqi': 'Asia/Urumqi', 'asia/ust-nera': 'Asia/Ust-Nera',
    'asia/vientiane': 'Asia/Vientiane', 'asia/vladivostok': 'Asia/Vladivostok', 'asia/yakutsk': 'Asia/Yakutsk',
    'asia/yekaterinburg': 'Asia/Yekaterinburg', 'asia/yerevan': 'Asia/Yerevan', 'atlantic/azores': 'Atlantic/Azores',
    'atlantic/bermuda': 'Atlantic/Bermuda', 'atlantic/canary': 'Atlantic/Canary', 'atlantic/cape_verde': 'Atlantic/Cape_Verde',
    'atlantic/faeroe': 'Atlantic/Faeroe', 'atlantic/madeira': 'Atlantic/Madeira', 'atlantic/reykjavik': 'Atlantic/Reykjavik',
    'atlantic/south_georgia': 'Atlantic/South_Georgia', 'atlantic/st_helena': 'Atlantic/St_Helena', 'atlantic/stanley': 'Atlantic/Stanley',
    'australia/adelaide': 'Australia/Adelaide', 'australia/brisbane': 'Australia/Brisbane', 'australia/broken_hill': 'Australia/Broken_Hill',
    'australia/darwin': 'Australia/Darwin', 'australia/eucla': 'Australia/Eucla', 'australia/hobart': 'Australia/Hobart',
    'australia/lindeman': 'Australia/Lindeman', 'australia/lord_howe': 'Australia/Lord_Howe', 'australia/melbourne': 'Australia/Melbourne',
    'australia/perth': 'Australia/Perth', 'australia/sydney': 'Australia/Sydney', 'brazil/acre': 'America/Rio_Branco',
    'brazil/denoronha': 'America/Noronha', 'brazil/east': 'America/Sao_Paulo', 'brazil/west': 'America/Manaus',
    'canada/eastern': 'America/Toronto', 'cet': 'Europe/Brussels', 'chile/continental': 'America/Santiago',
    'chile/easterisland': 'Pacific/Easter', 'cst6cdt': 'CST6CDT', 'eet': 'Europe/Athens',
    'est': 'America/Panama', 'est5edt': 'EST5EDT', 'etc/gmt': 'UTC',
    'etc/gmt+0': 'Etc/GMT+0', 'etc/gmt+1': 'Etc/GMT+1', 'etc/gmt+10': 'Etc/GMT+10',
    'etc/gmt+11': 'Etc/GMT+11', 'etc/gmt+12': 'Etc/GMT+12', 'etc/gmt+2': 'Etc/GMT+2', 'etc/gmt+3': 'Etc/GMT+3',
    'etc/gmt+4': 'Etc/GMT+4', 'etc/gmt+5': 'Etc/GMT+5', 'etc/gmt+6': 'Etc/GMT+6',
    'etc/gmt+7': 'Etc/GMT+7', 'etc/gmt+8': 'Etc/GMT+8', 'etc/gmt+9': 'Etc/GMT+9',
    'etc/gmt-1': 'Etc/GMT-1', 'etc/gmt-10': 'Etc/GMT-10', 'etc/gmt-11': 'Etc/GMT-11',
    'etc/gmt-12': 'Etc/GMT-12', 'etc/gmt-13': 'Etc/GMT-13', 'etc/gmt-14': 'Etc/GMT-14',
    'etc/gmt-2': 'Etc/GMT-2', 'etc/gmt-3': 'Etc/GMT-3', 'etc/gmt-4': 'Etc/GMT-4',
    'etc/gmt-5': 'Etc/GMT-5', 'etc/gmt-6': 'Etc/GMT-6', 'etc/gmt-7': 'Etc/GMT-7',
    'etc/gmt-8': 'Etc/GMT-8', 'etc/gmt-9': 'Etc/GMT-9', 'etc/gmt0': 'UTC',
    'etc/greenwich': 'UTC', 'etc/universal': 'UTC', 'etc/utc': 'UTC',
    'etc/zulu': 'UTC', 'europe/amsterdam': 'Europe/Amsterdam', 'europe/andorra': 'Europe/Andorra',
    'europe/astrakhan': 'Europe/Astrakhan', 'europe/athens': 'Europe/Athens', 'europe/belgrade': 'Europe/Belgrade',
    'europe/berlin': 'Europe/Berlin', 'europe/bratislava': 'Europe/Bratislava', 'europe/brussels': 'Europe/Brussels',
    'europe/bucharest': 'Europe/Bucharest', 'europe/budapest': 'Europe/Budapest', 'europe/busingen': 'Europe/Busingen',
    'europe/chisinau': 'Europe/Chisinau', 'europe/copenhagen': 'Europe/Copenhagen', 'europe/dublin': 'Europe/Dublin',
    'europe/gibraltar': 'Europe/Gibraltar', 'europe/guernsey': 'Europe/Guernsey', 'europe/helsinki': 'Europe/Helsinki',
    'europe/isle_of_man': 'Europe/Isle_of_Man', 'europe/istanbul': 'Europe/Istanbul', 'europe/jersey': 'Europe/Jersey',
    'europe/kaliningrad': 'Europe/Kaliningrad', 'europe/kiev': 'Europe/Kiev', 'europe/kirov': 'Europe/Kirov',
    'europe/lisbon': 'Europe/Lisbon', 'europe/ljubljana': 'Europe/Ljubljana', 'europe/london': 'Europe/London',
    'europe/luxembourg': 'Europe/Luxembourg', 'europe/madrid': 'Europe/Madrid', 'europe/malta': 'Europe/Malta',
    'europe/mariehamn': 'Europe/Mariehamn', 'europe/minsk': 'Europe/Minsk', 'europe/monaco': 'Europe/Monaco',
    'europe/moscow': 'Europe/Moscow', 'europe/oslo': 'Europe/Oslo', 'europe/paris': 'Europe/Paris',
    'europe/podgorica': 'Europe/Podgorica', 'europe/prague': 'Europe/Prague', 'europe/riga': 'Europe/Riga',
    'europe/rome': 'Europe/Rome', 'europe/samara': 'Europe/Samara', 'europe/san_marino': 'Europe/San_Marino',
    'europe/sarajevo': 'Europe/Sarajevo', 'europe/saratov': 'Europe/Saratov', 'europe/simferopol': 'Europe/Simferopol',
    'europe/skopje': 'Europe/Skopje', 'europe/sofia': 'Europe/Sofia', 'europe/stockholm': 'Europe/Stockholm',
    'europe/tallinn': 'Europe/Tallinn', 'europe/tirane': 'Europe/Tirane', 'europe/ulyanovsk': 'Europe/Ulyanovsk',
    'europe/vaduz': 'Europe/Vaduz', 'europe/vatican': 'Europe/Vatican', 'europe/vienna': 'Europe/Vienna',
    'europe/vilnius': 'Europe/Vilnius', 'europe/volgograd': 'Europe/Volgograd', 'europe/warsaw': 'Europe/Warsaw',
    'europe/zagreb': 'Europe/Zagreb', 'europe/zurich': 'Europe/Zurich', 'gmt': 'UTC',
    'gmt0': 'UTC', 'greenwich': 'UTC', 'hst': 'Pacific/Honolulu',
    'iceland': 'Atlantic/Reykjavik', 'indian/antananarivo': 'Indian/Antananarivo', 'indian/chagos': 'Indian/Chagos',
    'indian/christmas': 'Indian/Christmas', 'indian/cocos': 'Indian/Cocos', 'indian/comoro': 'Indian/Comoro',
    'indian/kerguelen': 'Indian/Kerguelen', 'indian/mahe': 'Indian/Mahe', 'indian/maldives': 'Indian/Maldives',
    'indian/mauritius': 'Indian/Mauritius', 'indian/mayotte': 'Indian/Mayotte', 'indian/reunion': 'Indian/Reunion',
    'iran': 'Asia/Tehran', 'israel': 'Asia/Jerusalem', 'jamaica': 'America/Jamaica',
    'japan': 'Asia/Tokyo', 'kwajalein': 'Pacific/Kwajalein', 'libya': 'Africa/Tripoli',
    'met': 'Europe/Brussels', 'mexico/bajanorte': 'America/Tijuana', 'mexico/bajasur': 'America/Mazatlan',
    'mexico/general': 'America/Mexico_City', 'mst': 'America/Phoenix', 'mst7mdt': 'MST7MDT',
    'navajo': 'America/Denver', 'nz': 'Pacific/Auckland', 'nz-chat': 'Pacific/Chatham',
    'pacific/apia': 'Pacific/Apia', 'pacific/auckland': 'Pacific/Auckland', 'pacific/bougainville': 'Pacific/Bougainville',
    'pacific/chatham': 'Pacific/Chatham', 'pacific/easter': 'Pacific/Easter', 'pacific/efate': 'Pacific/Efate',
    'pacific/enderbury': 'Pacific/Enderbury', 'pacific/fakaofo': 'Pacific/Fakaofo', 'pacific/fiji': 'Pacific/Fiji',
    'pacific/funafuti': 'Pacific/Funafuti', 'pacific/galapagos': 'Pacific/Galapagos', 'pacific/gambier': 'Pacific/Gambier',
    'pacific/guadalcanal': 'Pacific/Guadalcanal', 'pacific/guam': 'Pacific/Guam', 'pacific/honolulu': 'Pacific/Honolulu',
    'pacific/kiritimati': 'Pacific/Kiritimati', 'pacific/kosrae': 'Pacific/Kosrae', 'pacific/kwajalein': 'Pacific/Kwajalein',
    'pacific/majuro': 'Pacific/Majuro', 'pacific/marquesas': 'Pacific/Marquesas', 'pacific/midway': 'Pacific/Midway',
    'pacific/nauru': 'Pacific/Nauru', 'pacific/niue': 'Pacific/Niue', 'pacific/norfolk': 'Pacific/Norfolk',
    'pacific/noumea': 'Pacific/Noumea', 'pacific/pago_pago': 'Pacific/Pago_Pago', 'pacific/palau': 'Pacific/Palau',
    'pacific/pitcairn': 'Pacific/Pitcairn', 'pacific/ponape': 'Pacific/Ponape', 'pacific/port_moresby': 'Pacific/Port_Moresby',
    'pacific/rarotonga': 'Pacific/Rarotonga', 'pacific/saipan': 'Pacific/Saipan', 'pacific/tahiti': 'Pacific/Tahiti',
    'pacific/tarawa': 'Pacific/Tarawa', 'pacific/tongatapu': 'Pacific/Tongatapu', 'pacific/truk': 'Pacific/Truk',
    'pacific/wake': 'Pacific/Wake', 'pacific/wallis': 'Pacific/Wallis', 'poland': 'Europe/Warsaw',
    'portugal': 'Europe/Lisbon', 'prc': 'Asia/Shanghai', 'pst8pdt': 'PST8PDT',
    'roc': 'Asia/Taipei', 'rok': 'Asia/Seoul', 'singapore': 'Asia/Singapore',
    'turkey': 'Europe/Istanbul', 'universal': 'UTC', 'us/alaska': 'America/Anchorage',
    'us/aleutian': 'America/Adak', 'us/arizona': 'America/Phoenix', 'us/central': 'America/Chicago',
    'us/east-indiana': 'America/Indianapolis', 'us/eastern': 'America/New_York', 'us/hawaii': 'Pacific/Honolulu',
    'us/indiana-starke': 'America/Indiana/Knox', 'us/michigan': 'America/Detroit', 'us/mountain': 'America/Denver',
    'us/pacific': 'America/Los_Angeles', 'us/pacific-new': 'America/Los_Angeles', 'us/samoa': 'Pacific/Pago_Pago',
    'w-su': 'Europe/Moscow', 'wet': 'Europe/Lisbon', 'zulu': 'UTC',}
# Aliases que o Intl resolve e faltavam na tabela (v3.2.0,
# medidos contra Intl.DateTimeFormat: 82 nomes, ex.:
# Asia/Kolkata -> Asia/Calcutta, Europe/Kyiv -> Europe/Kiev,
# America/Nuuk -> America/Godthab, UTC). Sem eles, no Windows
# sem tzdata o Resumo afirmava America/Fortaleza tocando o
# alias no motor; com zoneinfo afirmava a grafia nao canonica.
_FUSOS_INTL.update({
    'africa/asmara': 'Africa/Asmera',
    'africa/timbuktu': 'Africa/Bamako',
    'america/argentina/buenos_aires': 'America/Buenos_Aires',
    'america/argentina/catamarca': 'America/Catamarca',
    'america/argentina/cordoba': 'America/Cordoba',
    'america/argentina/jujuy': 'America/Jujuy',
    'america/argentina/mendoza': 'America/Mendoza',
    'america/atikokan': 'America/Coral_Harbour',
    'america/atka': 'America/Adak',
    'america/ensenada': 'America/Tijuana',
    'america/indiana/indianapolis': 'America/Indianapolis',
    'america/kentucky/louisville': 'America/Louisville',
    'america/knox_in': 'America/Indiana/Knox',
    'america/montreal': 'America/Toronto',
    'america/nipigon': 'America/Toronto',
    'america/nuuk': 'America/Godthab',
    'america/pangnirtung': 'America/Iqaluit',
    'america/porto_acre': 'America/Rio_Branco',
    'america/rainy_river': 'America/Winnipeg',
    'america/rosario': 'America/Cordoba',
    'america/santa_isabel': 'America/Tijuana',
    'america/shiprock': 'America/Denver',
    'america/thunder_bay': 'America/Toronto',
    'america/virgin': 'America/St_Thomas',
    'america/yellowknife': 'America/Edmonton',
    'antarctica/south_pole': 'Antarctica/McMurdo',
    'asia/choibalsan': 'Asia/Ulaanbaatar',
    'asia/chongqing': 'Asia/Shanghai',
    'asia/chungking': 'Asia/Shanghai',
    'asia/dacca': 'Asia/Dhaka',
    'asia/harbin': 'Asia/Shanghai',
    'asia/ho_chi_minh': 'Asia/Saigon',
    'asia/istanbul': 'Europe/Istanbul',
    'asia/kashgar': 'Asia/Urumqi',
    'asia/kathmandu': 'Asia/Katmandu',
    'asia/kolkata': 'Asia/Calcutta',
    'asia/macao': 'Asia/Macau',
    'asia/tel_aviv': 'Asia/Jerusalem',
    'asia/thimbu': 'Asia/Thimphu',
    'asia/ujung_pandang': 'Asia/Makassar',
    'asia/ulan_bator': 'Asia/Ulaanbaatar',
    'asia/yangon': 'Asia/Rangoon',
    'atlantic/faroe': 'Atlantic/Faeroe',
    'atlantic/jan_mayen': 'Arctic/Longyearbyen',
    'australia/act': 'Australia/Sydney',
    'australia/canberra': 'Australia/Sydney',
    'australia/currie': 'Australia/Hobart',
    'australia/lhi': 'Australia/Lord_Howe',
    'australia/nsw': 'Australia/Sydney',
    'australia/north': 'Australia/Darwin',
    'australia/queensland': 'Australia/Brisbane',
    'australia/south': 'Australia/Adelaide',
    'australia/tasmania': 'Australia/Hobart',
    'australia/victoria': 'Australia/Melbourne',
    'australia/west': 'Australia/Perth',
    'australia/yancowinna': 'Australia/Broken_Hill',
    'canada/atlantic': 'America/Halifax',
    'canada/central': 'America/Winnipeg',
    'canada/east-saskatchewan': 'America/Regina',
    'canada/mountain': 'America/Edmonton',
    'canada/newfoundland': 'America/St_Johns',
    'canada/pacific': 'America/Vancouver',
    'canada/saskatchewan': 'America/Regina',
    'canada/yukon': 'America/Whitehorse',
    'etc/gmt-0': 'UTC', 'etc/uct': 'UTC',
    'europe/belfast': 'Europe/London',
    'europe/kyiv': 'Europe/Kiev',
    'europe/nicosia': 'Asia/Nicosia',
    'europe/tiraspol': 'Europe/Chisinau',
    'europe/uzhgorod': 'Europe/Kiev',
    'europe/zaporozhye': 'Europe/Kiev',
    'gb': 'Europe/London', 'gb-eire': 'Europe/London',
    'hongkong': 'Asia/Hong_Kong',
    'pacific/chuuk': 'Pacific/Truk',
    'pacific/johnston': 'Pacific/Honolulu',
    'pacific/kanton': 'Pacific/Enderbury',
    'pacific/pohnpei': 'Pacific/Ponape',
    'pacific/samoa': 'Pacific/Pago_Pago',
    'pacific/yap': 'Pacific/Truk',
    'utc': 'UTC',
})
# Regioes IANA conhecidas: nome Regiao/Cidade fora da tabela
# pode ser alias novo que o Intl do navegador aceita - o
# Resumo declara INCERTEZA e nao afirma nem o nome nem o
# padrao (v3.2.0). Regiao desconhecida (Marte/Olimpo) e
# invalido nomeado com padrao, igual ao motor.
_FUSO_REGIOES = frozenset((
    "africa", "america", "antarctica", "arctic", "asia",
    "atlantic", "australia", "brazil", "canada", "chile",
    "etc", "europe", "indian", "mexico", "pacific", "us"))
# Nomes que o zoneinfo do PC aceita mas o Intl do navegador
# RECUSA (medido v3.2.1): fora da lista da GUI e invalido
# nomeado no Resumo/editor, nunca incerteza nem aceito via
# zoneinfo. Etc/GMT+13/+14 idem (Intl so ate GMT+12/-14).
_FUSOS_INVALIDOS_INTL = frozenset((
    "etc/gmt+13", "etc/gmt+14", "factory", "localtime"))


def _fuso_offset_valido(texto):
    """Offset fixo que o Intl aceita: +-HH[:MM] ate 23:59."""
    if not isinstance(texto, str):
        return False
    m_offset = re.fullmatch(
        r"[+-]([0-9]{2})(?::?([0-9]{2}))?", texto)
    if not m_offset:
        return False
    return int(m_offset.group(1)) <= 23 and \
        int(m_offset.group(2) or 0) <= 59





def _fuso_radio_config(base):
    """(fuso_vigente, avisos): fuso fixo da radio do config.js.

    Lido pelo MESMO parser literal das insercoes (v3.1.6),
    igual ao motor/app: comentario antes nao engana,
    duplicada vale a ultima, template puro le, concatenacao/
    expressao/codigo fora do literal = incerteza declarada
    nomeando (nunca fuso confiante errado). Grafia igual ao
    Intl do navegador: minusculo de fuso IANA vale (canoniza
    a caixa), offset fixo +03:00/-03:00 vale, espaco em volta
    e invalido. Ausente/vazio/invalido = padrao
    America/Fortaleza com aviso quando invalido - fail-closed,
    nunca o fuso do ouvinte em silencio."""
    caminho = Path(base) / "config.js"
    try:
        with open(caminho, encoding="utf-8",
                  errors="replace") as arquivo_config:
            texto = arquivo_config.read(TETO_CONFIG_CHARS + 1)
    except OSError:
        return FUSO_RADIO_PADRAO, []
    estado, config, _avisos = _config_objeto_literal(texto)
    if estado == "ausente":
        return FUSO_RADIO_PADRAO, []
    if estado != "ok":
        # Incerteza (v3.1.7): NAO afirma fuso nenhum - a
        # linha do Resumo declara a incerteza em vez de
        # imprimir America/Fortaleza confiante tocando
        # outro fuso no motor.
        return None, [
            "fusoRadio: nao consegui ler com certeza o "
            "config.js (codigo fora do objeto literal, "
            "concatenacao/expressao no fusoRadio ou sintaxe que "
            "o Resumo nao le sem executar); o Resumo nao afirma "
            "o fuso vigente - vale o que o app mostra no "
            "console (padrao %s se o campo nao valer). Forma "
            "lida com certeza: fusoRadio: \"America/Fortaleza\" "
            "dentro de window.RADIO_CONFIG = { ...literal... }; "
            "e nada mais no arquivo." % FUSO_RADIO_PADRAO]
    pedido = config.get("fusoRadio")
    if pedido is None or isinstance(pedido, _JSUndefined) \
            or pedido == "":
        return FUSO_RADIO_PADRAO, []
    if not isinstance(pedido, str) or len(pedido) > 64:
        return FUSO_RADIO_PADRAO, [
            "fusoRadio invalido no config.js (%s): nao e texto "
            "de fuso; vale o padrao %s para todos os ouvintes. "
            "Corrija (ex.: America/Fortaleza, "
            "America/Sao_Paulo)." % (_repr_curto(pedido),
                                     FUSO_RADIO_PADRAO)]
    # Offset fixo igual ao Intl: +03, +03:00, +0300, -03:00.
    m_offset = re.fullmatch(r"([+-])([0-9]{2})(?::?([0-9]{2}))?",
                            pedido)
    if m_offset:
        horas = int(m_offset.group(2))
        minutos = int(m_offset.group(3) or 0)
        # Intl aceita offset ate 23:59 (v3.1.7: +15:00 e
        # +14:01 valem no motor; +24:00 nao).
        if horas <= 23 and minutos <= 59:
            return "%s%02d:%02d" % (m_offset.group(1), horas,
                                    minutos), []
    # IANA/alias sem diferenciar caixa, igual ao Intl:
    # canoniza pela tabela do Intl (zoneinfo do PC pode nao
    # ter alias nem tzdata no Windows - nao decide sozinho).
    canonico = _FUSOS_INTL.get(pedido.lower())
    if canonico:
        return canonico, []
    if pedido.lower() in _FUSOS_INVALIDOS_INTL:
        # Factory/localtime/Etc/GMT+13: zoneinfo aceita,
        # Intl recusa - invalido nomeado, sem incerteza.
        return FUSO_RADIO_PADRAO, [
            "fusoRadio invalido no config.js (%s): o "
            "navegador (Intl) nao aceita esse nome; vale o "
            "padrao %s para todos os ouvintes. Corrija "
            "(ex.: America/Fortaleza, UTC, +03:00)."
            % (_curto(pedido, 80), FUSO_RADIO_PADRAO)]
    try:
        from zoneinfo import ZoneInfo, available_timezones
        try:
            ZoneInfo(pedido)
            return pedido, []
        except Exception:
            canonico = {z.lower(): z
                        for z in available_timezones()
                        if z.lower() not in
                        _FUSOS_INVALIDOS_INTL}.get(
                            pedido.lower())
            if canonico:
                return canonico, []
    except Exception:
        pass
    m_regiao = re.fullmatch(
        r"([A-Za-z]+)/[A-Za-z0-9_+-]+(?:/[A-Za-z0-9_+-]+)?",
        pedido)
    if m_regiao and m_regiao.group(1).lower() in _FUSO_REGIOES:
        return None, [
            "fusoRadio %s: regiao IANA conhecida mas nome fora "
            "da tabela de aliases do Intl desta ferramenta - "
            "pode ser alias que o navegador aceita; o Resumo "
            "NAO afirma esse fuso nem o padrao %s. Vale o que "
            "o app mostra no console; para o Resumo afirmar, "
            "use um nome conhecido (ex.: America/Fortaleza, "
            "America/Sao_Paulo, Asia/Kolkata)."
            % (_curto(pedido, 80), FUSO_RADIO_PADRAO)]
    return FUSO_RADIO_PADRAO, [
        "fusoRadio invalido no config.js (%s): nao e um fuso "
        "IANA conhecido nem offset fixo (+03:00); vale o "
        "padrao %s para todos os ouvintes. Corrija (ex.: "
        "America/Fortaleza, America/Sao_Paulo; sem espaco em "
        "volta)." % (_curto(pedido, 80), FUSO_RADIO_PADRAO)]

def _insercoes_config(base, grade):
    """Le insercoesAutomaticas do config.js sem executar JS (v3.0.5).

    Parser de literal igual ao app/motor (ver bloco acima): regra
    ilegivel misturada avisa nomeando o indice, alias canoniza
    igual ao motor/app e duplicada avisa as duas grafias.
    Expressao nao literal avisa "nao consegui ler com certeza"
    sem diagnostico falso. Devolve (linhas_resumo, avisos)."""
    caminho = Path(base) / "config.js"
    avisos_arquivos = _avisos_exemplo_arquivos(base)
    try:
        # Leitura com teto (v3.1.0): config gigante nao entra
        # inteiro na memoria; TETO+1 basta p/ declarar o teto.
        with open(caminho, encoding="utf-8",
                  errors="replace") as arquivo_config:
            texto = arquivo_config.read(TETO_CONFIG_CHARS + 1)
    except OSError:
        return [], avisos_arquivos
    estado, elementos, (vinheta_a_cada, vinheta_fonte), \
        avisos_brutos = _config_insercoes_brutas(texto)
    avisos_config = avisos_brutos + avisos_arquivos
    if estado == "ausente":
        return [], avisos_config + _aviso_vinheta_intensa(
            vinheta_a_cada, vinheta_fonte)
    if estado == "incerto":
        if avisos_brutos and not any(
                "surrogate solto" in a for a in avisos_brutos):
            # Teto do parser: aviso ja nomeia o teto (v3.1.0).
            return [], avisos_arquivos + avisos_brutos
        return [], avisos_arquivos + avisos_brutos + [
                    "insercoesAutomaticas: nao consegui ler com "
                    "certeza o config.js (codigo fora do objeto "
                    "literal, expressao nao literal ou sintaxe que "
                    "o Resumo nao le sem executar); vale o que o "
                    "app mostra no console - o Resumo nao afirma "
                    "quais regras valem. Forma lida com certeza: "
                    "window.RADIO_CONFIG = { ...literal... }; e "
                    "nada mais no arquivo."]
    if estado == "nao-lista":
        return [], avisos_config + [
            "insercoesAutomaticas no config.js nao e uma "
            "lista [ ... ]; regras ignoradas pelo motor."] \
            + _aviso_vinheta_intensa(vinheta_a_cada, vinheta_fonte)
    linhas, avisos = [], list(avisos_config)
    pastas_grade = {k.lower() for k, v in grade.get("pastas", {}).items()
                    if v}
    pastas_grade.update("musicas/" + k.lower()
                        for k, v in grade.get("musicas", {}).items()
                        if v)
    vistas = {}
    duplicadas_total = [0]
    ativas = []  # (indice, pasta, a_cada, canonica)
    for idx, elemento in enumerate(elementos[:INSERCOES_MAX]):
        if isinstance(elemento, _JSBuraco):
            continue  # buraco [, {..}]: motor/app pulam, sem aviso
        if isinstance(elemento, _JSIncerto):
            avisos.append(
                "insercoesAutomaticas[%d] nao consegui ler com "
                "certeza (expressao que nao e literal simples); "
                "confira no app/console." % idx)
            continue
        if not isinstance(elemento, _JSObjeto):
            avisos.append(
                "insercoesAutomaticas[%d] ilegivel (%s): esperado "
                "objeto {pasta, aCadaMusicas}; regra ignorada pelo "
                "motor." % (idx, _repr_curto(elemento)))
            continue
        pasta = elemento.get("pasta")
        a_cada_valor = elemento.get("aCadaMusicas")
        incerto_campo = (
            "pasta" in elemento.incertos
            or "aCadaMusicas" in elemento.incertos
            or isinstance(pasta, _JSIncerto)
            or isinstance(a_cada_valor, _JSIncerto)
            or (elemento.spread
                and ("pasta" not in elemento.resolvidos
                     or "aCadaMusicas" not in elemento.resolvidos)))
        if incerto_campo:
            avisos.append(
                "insercoesAutomaticas[%d] nao consegui ler com "
                "certeza (pasta/aCadaMusicas nao e literal "
                "simples); confira no app/console." % idx)
            continue
        if not isinstance(pasta, str) or not _js_trim(pasta):
            avisos.append(
                "insercoesAutomaticas[%d] ilegivel: pasta ausente "
                "ou nao e texto; regra ignorada pelo motor." % idx)
            continue
        chave = _js_trim(pasta).replace("\\", "/")
        chave = "/".join(p for p in chave.split("/")
                         if p not in ("", ".")).lower()
        topo = chave.split("/")[0] if chave else ""
        if topo in PASTAS_PROIBIDAS_PASSO:
            avisos.append(
                "insercoesAutomaticas[%d]: pasta proibida '%s' "
                "ignorada pelo motor (backups/.git/icons/logo/"
                "slides/hora-certa)." % (idx, _curto(pasta)))
            continue
        if not chave or ".." in chave.split("/"):
            avisos.append(
                "insercoesAutomaticas[%d]: pasta '%s' invalida "
                "(caminho vazio ou com ..); regra ignorada pelo "
                "motor." % (idx, _curto(pasta)))
            continue
        if isinstance(a_cada_valor, bool) or \
                not isinstance(a_cada_valor, (int, float)) or \
                a_cada_valor != a_cada_valor or \
                a_cada_valor in (float("inf"), float("-inf")) or \
                int(a_cada_valor) != a_cada_valor or a_cada_valor < 1:
            avisos.append(
                "insercoesAutomaticas[%d]: aCadaMusicas invalido "
                "(%s) para '%s' (inteiro >= 1, sem fracao); regra "
                "ignorada pelo motor."
                % (idx, _js_numero_texto(a_cada_valor)
                   if isinstance(a_cada_valor, (int, float))
                   and not isinstance(a_cada_valor, bool)
                   else _repr_curto(a_cada_valor), _curto(pasta)))
            continue
        a_cada = a_cada_valor  # double JS; formata sem int exato
        canonica = chave
        if "/" not in chave and chave not in ("vinhetas", "comerciais"):
            if chave in PASTAS_MUSICAS or chave not in pastas_grade:
                canonica = "musicas/" + chave
        if canonica in vistas:
            idx0, grafia0 = vistas[canonica]
            duplicadas_total[0] += 1
            if duplicadas_total[0] <= EXEMPLOS_RESUMO_MAX:
                avisos.append(
                    "insercoesAutomaticas[%d]: regra duplicada "
                    "para '%s' (mesma pasta de '%s' na regra "
                    "[%d]); ignorada, a primeira vale."
                    % (idx, _curto(pasta), _curto(grafia0), idx0))
            continue
        vistas[canonica] = (idx, pasta)
        if canonica not in pastas_grade:
            avisos.append(
                "insercoesAutomaticas[%d]: pasta '%s' vazia ou "
                "inexistente na grade; insercao pulada ate colocar "
                "MP3 e gerar a grade de novo." % (idx, _curto(pasta)))
            continue
        ativas.append((idx, pasta, a_cada, canonica))
        linhas.append("%s a cada %s musica(s)"
                      % (_curto(_js_trim(pasta)),
                         _js_numero_texto(a_cada)))
    if duplicadas_total[0] > EXEMPLOS_RESUMO_MAX:
        avisos.append(
            "insercoesAutomaticas: %d regra(s) duplicada(s) no "
            "total; mostrados os primeiros %d exemplos acima e "
            "omitidos %d neste resumo - em cada duplicada a "
            "primeira vale e a repetida e ignorada."
            % (duplicadas_total[0], EXEMPLOS_RESUMO_MAX,
               duplicadas_total[0] - EXEMPLOS_RESUMO_MAX))
    for idx, pasta, a_cada, canonica in ativas:
        if a_cada == 1:
            avisos.append(
                "insercoesAutomaticas[%d]: '%s' a cada 1 musica e "
                "cadencia intensa; a alternancia justa com credito "
                "de atraso garante vez as outras insercoes e a "
                "vinheta, mas confira se e isso mesmo."
                % (idx, _curto(pasta)))
        if canonica in ("vinhetas/padrao", "vinhetas", "comerciais") \
                or canonica.startswith("comerciais/"):
            avisos.append(
                "insercoesAutomaticas[%d]: insercao em '%s' duplica "
                "a rotacao automatica da mesma pasta (vinheta "
                "padrao/comercial); o mesmo arquivo pode voltar "
                "pela insercao, confira." % (idx, _curto(pasta)))
    # Pai+filho por indice de ancestrais/descendentes (v3.0.9),
    # sem varrer pares; avisos na mesma ordem (pos, outra).
    # Agregado (v3.1.0): 400 regras aninhadas sao 79.800 pares -
    # enumerar todos inundava o Resumo (159 MB). Contagem exata
    # por ancestrais + tamanho da lista de descendentes, sem
    # enumerar par; primeiros PAI_FILHO_EXEMPLOS_MAX exemplos na
    # mesma ordem + resumo com total/omitidos e o aviso da dobra.
    _mapa_canonica = {}
    _mapa_prefixo = {}
    _pf_total = 0
    _pf_exemplos = 0
    for pos in range(len(ativas)):
        idx, pasta, _a, canonica = ativas[pos]
        ancestrais = []
        partes = canonica.split("/")
        prefixo = ""
        for parte in partes[:-1]:
            prefixo = prefixo + "/" + parte if prefixo else parte
            if prefixo in _mapa_canonica:
                ancestrais.append(_mapa_canonica[prefixo])
        descendentes = _mapa_prefixo.get(canonica, [])
        _pf_total += len(ancestrais) + len(descendentes)
        if _pf_exemplos < PAI_FILHO_EXEMPLOS_MAX and \
                (ancestrais or descendentes):
            faltam = PAI_FILHO_EXEMPLOS_MAX - _pf_exemplos
            for outra in heapq.nsmallest(
                    faltam, ancestrais + list(descendentes)):
                _i0, pasta0, _a0, _c0 = ativas[outra]
                avisos.append(
                    "insercoesAutomaticas[%d]: insercoes pai+filho "
                    "('%s' e '%s') se sobrepoem; o mesmo arquivo "
                    "pode tocar pelas duas regras."
                    % (idx, _curto(pasta0, 120), _curto(pasta, 120)))
                _pf_exemplos += 1
        _mapa_canonica.setdefault(canonica, pos)
        prefixo = ""
        for parte in partes[:-1]:
            prefixo = prefixo + "/" + parte if prefixo else parte
            _mapa_prefixo.setdefault(prefixo, []).append(pos)
    if _pf_total > _pf_exemplos:
        avisos.append(
            "insercoesAutomaticas: insercoes pai+filho se "
            "sobrepoem em %d pares de regras no total; mostrados "
            "os primeiros %d exemplos acima e omitidos %d pares "
            "neste resumo - em cada par o mesmo arquivo pode "
            "tocar pelas duas regras (dobra). Confira as pastas "
            "pai/filho das regras ativas."
            % (_pf_total, _pf_exemplos, _pf_total - _pf_exemplos))
    taxa = sum(1.0 / a for _i, _p, a, _c in ativas)
    taxa_vinheta = 1.0 / vinheta_a_cada if vinheta_a_cada > 0 else 0.0
    avisos.extend(_aviso_vinheta_intensa(vinheta_a_cada,
                                         vinheta_fonte))
    if taxa + taxa_vinheta > 1.000001:
        avisos.append(
            "insercoesAutomaticas: saturacao - insercoes "
            "(%.2f/musica) + vinheta automatica (%.2f/musica, "
            "pior bloco aplicavel: %s, vinheta a cada %d musica) "
            "passam de 1 por musica; o espacamento minimo reparte "
            "as vagas e a taxa real de cada regra fica abaixo da "
            "nominal (igual ao app)."
            % (taxa, taxa_vinheta, vinheta_fonte, vinheta_a_cada))
    return linhas, avisos


# ---- Tabela canonica de validacao config (v3.2.2) ----
# UMA regra por campo, a mesma do motor.js (resolverOpcoes/
# validarConfig) e do app.js: tipo errado, fracao em campo
# inteiro e valor ABAIXO do minimo sao INVALIDOS (vale o
# nivel seguinte/padrao, nomeando o valor que vale; nunca
# floor nem gruda no minimo). Acima do teto CORTA no teto
# nomeando, exceto volumePadrao/slidesSegundos (sem corte
# declarado: fora da faixa = invalido, vale o padrao).
# Minutos: lista de inteiros 0..59, valem as primeiras
# 1.000 entradas, entrada invalida/fracao fora, duplicada
# deduplica sem aviso; lista nao vazia sem nenhum minuto
# valido = campo invalido (nivel seguinte/padrao); lista
# vazia e escolha valida (sem marcas). vinhetaPasta: texto
# cortado em 1.000 unidades UTF-16 (igual ao cortarTexto
# do motor/app), nao-texto = invalido.
# Padrao de sinal/sinalModo/sinalJanelaSegundos e LEGADO:
# sem valor valido no nivel, segue horaCerta/horaCertaModo/
# horaCertaJanelaSegundos efetivos (padrao isolado abaixo
# so vale se a hora certa tambem cair no padrao).
# A GUI (frente B) consome TABELA_CAMPOS_CONFIG_V322 +
# valor_que_vale_campo/problema_campo_config: nao redefinir
# faixa/inteiro/padrao na tela.
# campo: (tipo, minimo, maximo, inteiro, padrao, corte)
#   tipo: bool|enum|numero|minutos|texto
#   corte: "teto" corta acima do maximo; "invalido" acima
#          do maximo tambem invalida (vale padrao)
TABELA_CAMPOS_CONFIG_V322 = {
    "nome": ("texto", None, None, False, "Sua Radio", None),
    "slogan": ("texto", None, None, False, "", None),
    "mostrarNomeSlogan": ("bool", None, None, False, False, None),
    "fusoRadio": ("texto", None, None, False,
                  "America/Fortaleza", None),
    "autoplay": ("bool", None, None, False, False, None),
    "volumePadrao": ("numero", 0, 1, False, 0.9, "invalido"),
    "slidesSegundos": ("numero", 1, 3600, True, 8, "invalido"),
    "vinhetaACada": ("numero", 0, 999, True, 3, "teto"),
    "vinhetaPasta": ("texto", None, 1000, False, "", "teto"),
    "comerciais": ("bool", None, None, False, True, None),
    "comerciaisMinutos": ("minutos", 0, 59, True,
                          [15, 30, 45], "teto"),
    "comerciaisPorIntervalo": ("numero", 1, 99, True, 2, "teto"),
    "comerciaisModo": ("enum", ("aguardar", "cortar"), None,
                       False, "aguardar", None),
    "janelaComercialSegundos": ("numero", 0, 86400, True,
                                300, "teto"),
    "sinal": ("bool", None, None, False, True, None),
    "sinalMinutos": ("minutos", 0, 59, True, [0], "teto"),
    "sinalQuantidade": ("numero", 0, 99, True, 1, "teto"),
    "sinalModo": ("enum", ("aguardar", "cortar"), None,
                  False, "aguardar", None),
    "sinalJanelaSegundos": ("numero", 0, 86400, True, 180,
                            "teto"),
    "horaCerta": ("bool", None, None, False, True, None),
    "horaCertaMinutos": ("minutos", 0, 59, True, [0], "teto"),
    "horaCertaQuantidade": ("numero", 0, 99, True, 1, "teto"),
    "horaCertaModo": ("enum", ("aguardar", "cortar"), None,
                      False, "aguardar", None),
    "horaCertaJanelaSegundos": ("numero", 0, 86400, True,
                                180, "teto"),
    "sinalHoraOrdem": ("enum", ("sinal-hora", "hora-sinal"),
                       None, False, "sinal-hora", None),
    "supressaoSinalHoraMinutos": ("numero", 0, 1440, True,
                                  10, "teto"),
    "espacamentoInsercaoVinhetaMusicas": (
        "numero", 0, 999, True, 1, "teto"),
    "repeticaoMinimaMusicaMinutos": ("numero", 0, 10080,
                                     True, 0, "teto"),
    "repeticaoMinimaArtistaMinutos": ("numero", 0, 10080,
                                      True, 0, "teto"),
    "pastasNovasNaRotacao": ("bool", None, None, False,
                             False, None),
    # Fora do config, mesma tabela (programacao/insercao):
    "aCadaMusicas": ("numero", 1, None, True, None, None),
    "janelaSegundos": ("numero", 0, 86400, True, 180, "teto"),
    "quantidade": ("numero", 1, 999, True, 1, "teto"),
}
_CAMPOS_BOOL_V320 = tuple(
    c for c, t in TABELA_CAMPOS_CONFIG_V322.items()
    if t[0] == "bool")
_CAMPOS_MINUTOS_V320 = tuple(
    c for c, t in TABELA_CAMPOS_CONFIG_V322.items()
    if t[0] == "minutos")
_CAMPOS_MODO_V320 = ("comerciaisModo", "sinalModo",
                     "horaCertaModo")
_CAMPOS_NUM_V320 = {
    c: (t[1], t[2], t[3])
    for c, t in TABELA_CAMPOS_CONFIG_V322.items()
    if t[0] == "numero"}


def _cortar_texto_utf16(texto, maximo):
    """Corte igual ao cortarTexto JS: maximo unidades
    UTF-16, sem surrogate alto solto no fim."""
    unidades = texto.encode("utf-16-le", "surrogatepass")
    if len(unidades) <= maximo * 2:
        return texto
    cortado = unidades[:maximo * 2].decode(
        "utf-16-le", "surrogatepass")
    if cortado and 0xD800 <= ord(cortado[-1]) <= 0xDBFF:
        cortado = cortado[:-1]
    return cortado


def _numero_js_valido(valor):
    return (not isinstance(valor, bool)
            and isinstance(valor, (int, float))
            and valor == valor
            and valor not in (float("inf"), float("-inf")))


def valor_que_vale_campo(campo, valor, padrao=None):
    """(efetivo, motivo_ou_None, estado) pela tabela
    canonica v3.2.2. estado: "ok"|"corte"|"invalido".
    padrao = valor do nivel seguinte (bloco -> config ->
    padrao da tabela); sem padrao usa o da tabela.
    Funcao pura: Resumo e GUI consomem a mesma regra."""
    spec = TABELA_CAMPOS_CONFIG_V322.get(campo)
    if spec is None:
        return valor, None, "ok"
    tipo, minimo, maximo, inteiro, padrao_tabela, corte = spec
    if padrao is None:
        padrao = (list(padrao_tabela)
                  if isinstance(padrao_tabela, list)
                  else padrao_tabela)
    if isinstance(valor, _JSUndefined):
        return padrao, None, "ok"
    if tipo == "bool":
        if isinstance(valor, bool):
            return valor, None, "ok"
        return padrao, ("esperado true/false, veio %s"
                        % _repr_curto(valor)), "invalido"
    if tipo == "enum":
        if valor in minimo:
            return valor, None, "ok"
        return padrao, ("esperado %s, veio %s"
                        % (" ou ".join('"%s"' % v
                                       for v in minimo),
                           _repr_curto(valor))), "invalido"
    if tipo == "minutos":
        if not isinstance(valor, list):
            return padrao, ("esperado lista de minutos "
                            "[0..59], veio %s"
                            % _repr_curto(valor)), "invalido"
        vistos = set()
        saida = []
        invalidos = 0
        for item in valor[:1000]:
            if isinstance(item, _JSBuraco):
                invalidos += 1
                continue
            if not _numero_js_valido(item) or \
                    int(item) != item or \
                    not minimo <= item <= maximo:
                invalidos += 1
                continue
            minuto = int(item)
            if minuto not in vistos:
                vistos.add(minuto)
                saida.append(minuto)
        motivos = []
        estado = "ok"
        if len(valor) > 1000:
            motivos.append(
                "lista com %d entradas cortada nas "
                "primeiras 1.000" % len(valor))
            estado = "corte"
        if invalidos:
            motivos.append(
                "%d item(ns) invalido(s)/fracao ignorado(s)"
                % invalidos)
            if estado == "ok":
                estado = "invalido"
        if valor and not saida:
            # So invalidos nas primeiras 1.000: campo
            # invalido inteiro, igual ao motor.
            return padrao, ("; ".join(motivos) or
                            "sem minuto valido"), "invalido"
        return sorted(saida), ("; ".join(motivos)
                               or None), estado
    if tipo == "numero":
        if not _numero_js_valido(valor):
            return padrao, ("esperado numero, veio %s"
                            % _repr_curto(valor)), "invalido"
        if inteiro and int(valor) != valor:
            return padrao, ("esperado inteiro entre %s e %s, "
                            "veio fracao %s"
                            % (minimo, maximo,
                               _js_numero_texto(valor))), \
                "invalido"
        if valor < minimo:
            return padrao, ("abaixo do minimo %s: %s"
                            % (minimo,
                               _js_numero_texto(valor))), \
                "invalido"
        if maximo is not None and valor > maximo:
            if corte == "teto":
                return maximo, (
                    "valor %s cortado no teto %s"
                    % (_js_numero_texto(valor), maximo)), \
                    "corte"
            return padrao, ("fora da faixa %s..%s: %s"
                            % (minimo, maximo,
                               _js_numero_texto(valor))), \
                "invalido"
        return (int(valor) if inteiro else valor), None, "ok"
    if tipo == "texto":
        if not isinstance(valor, str):
            return padrao, ("esperado texto, veio %s"
                            % _repr_curto(valor)), "invalido"
        if maximo is not None and len(
                valor.encode("utf-16-le",
                             "surrogatepass")) > maximo * 2:
            return _cortar_texto_utf16(valor, maximo), (
                "texto com %d caracteres cortado em %d "
                "(teto do motor)"
                % (len(valor), maximo)), "corte"
        return valor, None, "ok"
    return valor, None, "ok"


def problema_campo_config(campo, valor):
    """Problema p/ o editor nao gravar (v3.2.2): invalido
    E corte sao problema (a tela mostra a faixa da tabela;
    gravar acima do teto so com o motor cortando em
    silencio na tela nao vale). None = grava como esta."""
    if campo not in TABELA_CAMPOS_CONFIG_V322:
        return None
    _efetivo, motivo, estado = valor_que_vale_campo(
        campo, valor)
    if estado == "ok":
        return None
    return motivo


def _problema_campo_v320(campo, valor):
    """Problema de tipo/faixa do campo, ou None (v3.2.2:
    mesma tabela canonica do motor/Resumo)."""
    if isinstance(valor, _JSUndefined):
        return None
    return problema_campo_config(campo, valor)


def _link_rede_perigoso(link):
    """Link de rede com esquema perigoso (v3.2.1).

    javascript:/data:/vbscript:/file:/blob: em rede vira
    clique que executa/baixa no app; navegador ainda tira
    tab/quebra de linha do esquema (java\tscript:), entao
    a checagem remove controles antes de comparar."""
    if not isinstance(link, str):
        return False
    limpo = re.sub(r"[\x00-\x20\x7f]+", "", link).lower()
    return limpo.startswith((
        "javascript:", "data:", "vbscript:", "file:",
        "blob:", "about:"))

def _resumo_config_v320(base, grade):
    """(linhas, avisos) dos campos novos do config (v3.2.0).

    Le pelo mesmo parser literal; incerto = sem linha nova
    (a incerteza ja e declarada nas insercoes/fuso). Campo
    presente com tipo errado avisa nomeando e a linha usa o
    padrao declarado, nunca o valor quebrado em silencio."""
    caminho = Path(base) / "config.js"
    try:
        with open(caminho, encoding="utf-8",
                  errors="replace") as arquivo_config:
            texto = arquivo_config.read(TETO_CONFIG_CHARS + 1)
    except OSError:
        return [], []
    estado, config, _avisos = _config_objeto_literal(texto)
    if estado != "ok" or not isinstance(config, dict):
        return [], []
    padroes = config_padrao_v320()
    avisos = []
    efetivo = {}

    def _efetivo_resumo(campo, valor, padrao):
        """(efetivo, motivo_ou_None) igual ao motor/config.

        v3.2.2: delega na tabela canonica
        (valor_que_vale_campo) - fracao/abaixo do minimo/
        tipo errado invalida e vale o nivel seguinte/
        padrao nomeando; acima do teto corta no teto;
        minutos sem valido cai no padrao; vinhetaPasta
        corta em 1.000. Sem floor/clamp divergente."""
        efetivo_campo, motivo, _estado = \
            valor_que_vale_campo(campo, valor, padrao)
        return efetivo_campo, motivo

    # Hora certa antes do sinal: sinal invalido/ausente
    # segue o efetivo dela (legado do motor).
    _ordem_resumo = (["horaCerta", "horaCertaModo",
                      "horaCertaJanelaSegundos"]
                     + [c for c in padroes if c not in (
                         "horaCerta", "horaCertaModo",
                         "horaCertaJanelaSegundos")])
    for campo in _ordem_resumo:
        if campo in ("cores", "redes", "insercoesAutomaticas",
                     "blocos"):
            efetivo[campo] = config.get(campo, padroes[campo])
            continue
        if campo in config and not isinstance(
                config[campo], _JSUndefined):
            # Sinal sem campo valido segue a hora certa
            # (legado do motor): padrao do sinal = efetivo
            # da hora certa, nao o padrao isolado.
            padrao_campo = padroes[campo]
            if campo == "sinal":
                padrao_campo = efetivo.get(
                    "horaCerta", padroes["horaCerta"])
            elif campo == "sinalModo":
                padrao_campo = efetivo.get(
                    "horaCertaModo", padroes["horaCertaModo"])
            elif campo == "sinalJanelaSegundos":
                padrao_campo = efetivo.get(
                    "horaCertaJanelaSegundos",
                    padroes["horaCertaJanelaSegundos"])
            valor_efetivo, motivo = _efetivo_resumo(
                campo, config[campo], padrao_campo)
            efetivo[campo] = valor_efetivo
            if motivo:
                avisos.append(
                    "config.%s com tipo/valor errado (%s): "
                    "vale %s no motor; corrija na aba Grade "
                    "automatica/Radio da ferramenta ou no "
                    "config.js."
                    % (campo, motivo,
                       _repr_curto(valor_efetivo)))
        else:
            if campo == "sinal":
                efetivo[campo] = efetivo.get(
                    "horaCerta", padroes["horaCerta"])
            elif campo == "sinalModo":
                efetivo[campo] = efetivo.get(
                    "horaCertaModo", padroes["horaCertaModo"])
            elif campo == "sinalJanelaSegundos":
                efetivo[campo] = efetivo.get(
                    "horaCertaJanelaSegundos",
                    padroes["horaCertaJanelaSegundos"])
            else:
                efetivo[campo] = padroes[campo]
    # cores/redes invalidos nomeados igual ao app (v3.2.1).
    cores_resumo = config.get("cores")
    if cores_resumo is not None and not isinstance(
            cores_resumo, _JSUndefined):
        if not isinstance(cores_resumo, dict):
            avisos.append(
                "config.cores com tipo errado (%s): esperado "
                "objeto de cores; valem as cores padrao."
                % _repr_curto(cores_resumo))
        else:
            for sub_cor in padroes["cores"]:
                if sub_cor in cores_resumo and not (
                        isinstance(cores_resumo[sub_cor], str)
                        and re.fullmatch(
                            r"#[0-9a-fA-F]{6}",
                            cores_resumo[sub_cor])):
                    avisos.append(
                        "config.cores.%s invalida (%s): "
                        "esperado #rrggbb; vale a cor padrao."
                        % (sub_cor,
                           _repr_curto(cores_resumo[sub_cor])))
    redes_resumo = config.get("redes")
    if redes_resumo is not None and not isinstance(
            redes_resumo, _JSUndefined):
        if not isinstance(redes_resumo, dict):
            avisos.append(
                "config.redes com tipo errado (%s): esperado "
                "objeto nome -> link; redes ignoradas."
                % _repr_curto(redes_resumo))
        else:
            for nome_rede_r, link_r in redes_resumo.items():
                if not isinstance(link_r, str):
                    avisos.append(
                        "config.redes.%s com tipo errado "
                        "(%s): link nao e texto, rede "
                        "ignorada." % (nome_rede_r,
                                       _repr_curto(link_r)))
                elif _link_rede_perigoso(link_r):
                    avisos.append(
                        "config.redes.%s com link perigoso "
                        "(%s): rede ignorada pelo app; cole "
                        "o link https completo."
                        % (nome_rede_r, _curto(link_r, 60)))

    def _minutos(campo):
        return ",".join(":%02d" % int(m)
                        for m in efetivo[campo]) or "nenhum"

    def _num(campo):
        valor = efetivo[campo]
        return _js_numero_texto(valor) \
            if isinstance(valor, (int, float)) else str(valor)

    linhas = [
        "Comerciais: %s | marcas %s | %s por marca | modo "
        "%s | janela %ss"
        % ("ligados" if efetivo["comerciais"]
           else "DESLIGADOS (comerciais: false global)",
           _minutos("comerciaisMinutos"),
           _num("comerciaisPorIntervalo"),
           efetivo["comerciaisModo"],
           _num("janelaComercialSegundos")),
        "Sinal: %s | minutos %s | quantidade %s | modo %s "
        "| janela %ss"
        % ("ligado" if efetivo["sinal"] else "desligado",
           _minutos("sinalMinutos"), _num("sinalQuantidade"),
           efetivo["sinalModo"], _num("sinalJanelaSegundos")),
        "Hora certa: %s | minutos %s | quantidade %s | modo "
        "%s | janela %ss | ordem %s | supressao sinal/hora "
        "%s min"
        % ("ligada" if efetivo["horaCerta"] else "desligada",
           _minutos("horaCertaMinutos"),
           _num("horaCertaQuantidade"),
           efetivo["horaCertaModo"],
           _num("horaCertaJanelaSegundos"),
           efetivo["sinalHoraOrdem"],
           _num("supressaoSinalHoraMinutos")),
        "Vinheta: a cada %s musica(s) da pasta %s | "
        "espacamento insercao/vinheta %s musica(s) | pastas "
        "novas na rotacao: %s"
        % (_num("vinhetaACada"),
           _curto(str(efetivo["vinhetaPasta"]), 80)
           or "rotacao padrao (vinhetas/ + vinhetas/padrao/)",
           _num("espacamentoInsercaoVinhetaMusicas"),
           "sim" if efetivo["pastasNovasNaRotacao"]
           else "nao"),
        "Repeticao minima: mesma musica %s min | mesmo "
        "artista %s min"
        % (_num("repeticaoMinimaMusicaMinutos"),
           _num("repeticaoMinimaArtistaMinutos")),
    ]
    # Relaxamento com acervo pequeno, nomeado: repeticao
    # maior que o acervo de musicas nao se sustenta o dia
    # todo - o motor relaxa (repete antes) e o Resumo diz.
    arquivos = grade.get("arquivos") if isinstance(
        grade, dict) else None
    acervo_seg = 0.0
    artistas = set()
    if isinstance(arquivos, dict):
        for rel, item in arquivos.items():
            if not isinstance(item, dict):
                continue
            topo = str(rel).split("/")[0].lower()
            if topo in ("vinhetas", "comerciais",
                        "hora-certa"):
                continue
            duracao = item.get("duracao")
            if isinstance(duracao, (int, float)) and \
                    duracao == duracao and duracao > 0:
                acervo_seg += duracao
            titulo = item.get("titulo")
            if isinstance(titulo, str) and " - " in titulo:
                artistas.add(titulo.split(" - ")[0]
                             .strip().lower())
    acervo_min = acervo_seg / 60.0
    rep_musica = efetivo["repeticaoMinimaMusicaMinutos"]
    rep_artista = efetivo["repeticaoMinimaArtistaMinutos"]
    if isinstance(rep_musica, (int, float)) and rep_musica > 0 \
            and acervo_min > 0 and rep_musica > acervo_min:
        avisos.append(
            "repeticaoMinimaMusicaMinutos %s maior que o "
            "acervo de musicas (%.0f min no total): a regra "
            "RELAXA com acervo pequeno (a musica repete "
            "antes do prazo para nao haver buraco). Ponha "
            "mais musicas ou baixe a repeticao minima."
            % (_num("repeticaoMinimaMusicaMinutos"),
               acervo_min))
    if isinstance(rep_artista, (int, float)) \
            and rep_artista > 0 and acervo_min > 0 and (
                rep_artista > acervo_min
                or (artistas and len(artistas) <= 2)):
        avisos.append(
            "repeticaoMinimaArtistaMinutos %s com acervo "
            "pequeno (%.0f min, %d artista(s) reconhecido(s) "
            "pelo titulo): a regra pode RELAXAR (artista "
            "repete antes do prazo para nao haver buraco)."
            % (_num("repeticaoMinimaArtistaMinutos"),
               acervo_min, len(artistas)))
    # Blocos (v3.2.1): sobrescrita com tipo errado/teto
    # nomeada igual ao motor (vale nivel seguinte ou
    # corta no teto) e repeticao minima SOBRESCEITA no
    # bloco maior que o acervo relaxa nomeando o bloco -
    # antes so o campo geral tinha diagnostico.
    blocos_resumo = config.get("blocos")
    if blocos_resumo is not None and not isinstance(
            blocos_resumo, _JSUndefined):
        if not isinstance(blocos_resumo, list):
            avisos.append(
                "config.blocos com tipo errado (%s): "
                "esperado lista de blocos; valem os blocos "
                "padrao de periodo."
                % _repr_curto(blocos_resumo))
        else:
            if len(blocos_resumo) > 1000:
                avisos.append(
                    "config.blocos com %d blocos cortados "
                    "nos primeiros 1.000 (teto do motor); "
                    "o resto e ignorado."
                    % len(blocos_resumo))
            avisos_bloco = []
            for idx_bloco, bloco_r in enumerate(
                    blocos_resumo[:1000]):
                if isinstance(bloco_r, _JSBuraco):
                    continue
                if not isinstance(bloco_r, dict):
                    avisos_bloco.append(
                        "config.blocos[%d] com tipo errado "
                        "(%s): esperado objeto do bloco; "
                        "bloco ignorado pelo motor."
                        % (idx_bloco, _repr_curto(bloco_r)))
                    continue
                nome_bloco_r = bloco_r.get("nome")
                rotulo_bloco_r = (
                    "bloco %s" % _curto(str(nome_bloco_r), 40)
                    if isinstance(nome_bloco_r, str)
                    and nome_bloco_r.strip()
                    else "bloco [%d]" % idx_bloco)
                dias_r = bloco_r.get("dias")
                if dias_r is not None and not isinstance(
                        dias_r, _JSUndefined):
                    dias_ok = isinstance(dias_r, list) and any(
                        isinstance(d, (int, float))
                        and not isinstance(d, bool)
                        and d == d and int(d // 1) == d
                        and 0 <= d <= 6 for d in dias_r)
                    if not dias_ok:
                        avisos_bloco.append(
                            "config.blocos[%d].dias com "
                            "tipo/valor errado (%s): sem dia "
                            "valido valem TODOS os dias no "
                            "motor."
                            % (idx_bloco,
                               _repr_curto(dias_r)))
                for campo_hora in ("inicio", "fim"):
                    if campo_hora in bloco_r and \
                            _horario_bloco(
                                bloco_r.get(campo_hora),
                                campo_hora == "fim") is None:
                        avisos_bloco.append(
                            "config.blocos[%d].%s com "
                            "horario invalido (%s): vale %s "
                            "no motor."
                            % (idx_bloco, campo_hora,
                               _repr_curto(
                                   bloco_r.get(campo_hora)),
                               "24:00" if campo_hora == "fim"
                               else "00:00"))
                # Legado por bloco (v3.2.2): sinal/modo/
                # janela invalidos no bloco valem o config
                # se ele tiver valor valido; senao seguem a
                # hora certa efetiva DO BLOCO (igual ao
                # resolverOpcoes), nao a global.
                def _efetivo_bloco_legado(campo_legado,
                                          campo_hora_legado):
                    bruto_cfg = config.get(campo_legado)
                    if campo_legado in config and not \
                            isinstance(bruto_cfg,
                                       _JSUndefined):
                        _e, _m, estado_cfg = \
                            valor_que_vale_campo(
                                campo_legado, bruto_cfg,
                                efetivo.get(campo_legado))
                        if estado_cfg != "invalido":
                            return efetivo.get(campo_legado)
                    bruto_hora = bloco_r.get(campo_hora_legado)
                    if campo_hora_legado in bloco_r and not \
                            isinstance(bruto_hora,
                                       _JSUndefined):
                        efetivo_hora, _m2, _e2 = \
                            valor_que_vale_campo(
                                campo_hora_legado, bruto_hora,
                                efetivo.get(campo_hora_legado))
                        return efetivo_hora
                    return efetivo.get(campo_hora_legado)
                _legado_bloco = {
                    "sinal": _efetivo_bloco_legado(
                        "sinal", "horaCerta"),
                    "sinalModo": _efetivo_bloco_legado(
                        "sinalModo", "horaCertaModo"),
                    "sinalJanelaSegundos":
                        _efetivo_bloco_legado(
                            "sinalJanelaSegundos",
                            "horaCertaJanelaSegundos"),
                }
                for campo_r in bloco_r:
                    if campo_r in ("nome", "inicio", "fim",
                                   "dias", "pasta"):
                        continue
                    if campo_r not in padroes or campo_r in (
                            "cores", "redes",
                            "insercoesAutomaticas", "blocos",
                            "nome", "slogan", "fusoRadio",
                            "mostrarNomeSlogan", "autoplay",
                            "volumePadrao", "slidesSegundos"):
                        continue  # desconhecido: preservado
                    valor_r = bloco_r[campo_r]
                    if isinstance(valor_r, _JSUndefined):
                        continue
                    padrao_r = efetivo.get(campo_r,
                                           padroes[campo_r])
                    if campo_r in _legado_bloco:
                        padrao_r = _legado_bloco[campo_r]
                    efetivo_r, motivo_r = _efetivo_resumo(
                        campo_r, valor_r, padrao_r)
                    if motivo_r:
                        avisos_bloco.append(
                            "config.blocos[%d].%s com "
                            "tipo/valor errado (%s): vale "
                            "%s no motor (nivel seguinte/"
                            "teto); corrija na aba Grade "
                            "automatica ou no config.js."
                            % (idx_bloco, campo_r, motivo_r,
                               _repr_curto(efetivo_r)))
                    if campo_r in (
                            "repeticaoMinimaMusicaMinutos",
                            "repeticaoMinimaArtistaMinutos") \
                            and isinstance(
                                efetivo_r, (int, float)) \
                            and efetivo_r > 0 \
                            and acervo_min > 0 \
                            and efetivo_r > acervo_min:
                        avisos_bloco.append(
                            "%s sobrescreve %s para %s min, "
                            "maior que o acervo de musicas "
                            "(%.0f min): a regra RELAXA "
                            "nesse bloco (repete antes do "
                            "prazo para nao haver buraco)."
                            % (rotulo_bloco_r, campo_r,
                               _js_numero_texto(efetivo_r),
                               acervo_min))
            avisos.extend(avisos_bloco[:20])
            if len(avisos_bloco) > 20:
                avisos.append(
                    "config.blocos: mais %d aviso(s) de "
                    "bloco omitido(s) neste resumo (total "
                    "%d); corrija os nomeados e gere de "
                    "novo." % (len(avisos_bloco) - 20,
                               len(avisos_bloco)))
    return linhas, avisos


# NFD (v3.1.1): credencia/confidencia com e + U+0302 combinante
# (crede\u0302nc/confide\u0302nc) barram igual a forma composta
# com \u00ea; anotacao/autenticacao NFD ja caem em anotac/
# autenticac (o c antes da cedilha combinante U+0327).
_BARRADO_TOCOS = ("senha", "token", "segredo", "anotac", "anota\u00e7",
                  "anotac\u0327",
                  "password", "passwd", "passphrase", "secret",
                  "credencia", "cred\u00eanc", "crede\u0302nc",
                  "credential",
                  "apikey", "api-key", "api_key", "api key", "chave",
                  "confidencia", "confid\u00eanc", "confide\u0302nc",
                  "autentica\u00e7", "autenticac",
                  "autenticac\u0327",
                  "private-key", "private_key", "private key",
                  "privatekey", "backup")
_BARRADO_EXT_OK = (".mp3", ".png", ".jpg", ".jpeg", ".webp",
                   ".gif", ".ico", ".svg")


def _nome_barrado_gitignore(nome):
    """Espelho do .gitignore (v3.0.7) p/ nome de arquivo: True =
    nao sobe no Git. Qualquer caixa/nivel: credenciais, api key
    com espaco, chave, ANOTACAO com cedilha, .env no meio do nome
    (config.env, prod.env.local, .envrc), chave/pem/p12 com
    sufixo (cert.pem.bak), id_rsa no meio (backup_id_rsa.txt),
    MANUAL/PASSO/PDF/zip/7z em qualquer caixa. Audio/imagem com
    nome de segredo SOBE (senha-vitoria.mp3, token.PNG), mas o
    bloco forte (.env/.key/.pem/id_*) barra mesmo com extensao
    de midia depois (config.env.mp3, id_rsa.mp3 nao sobem).
    .gitignore nao e cofre: nome diferente escapa e upload pelo
    site nao le .gitignore - docs declaram."""
    baixo = nome.lower()
    if baixo in ("manual.txt", "passo_a_passo.txt", "desktop.ini",
                 "thumbs.db", ".ds_store"):
        return True
    if baixo in (".github", "__pycache__", ".gitmodules",
                 ".aws", ".ssh"):
        return True  # arquivo/pasta/symlink, qualquer nivel/caixa
    if re.match(r"\.(aws|ssh)(\.|$)", baixo):
        return True
    if baixo.endswith((".pdf", ".zip", ".rar", ".7z", ".pyc",
                       ".tmp", ".bak", ".old", ".exe", ".bat",
                       ".ps1", ".cmd", ".msi", ".vbs", ".sh",
                       ".dll", ".com")):
        return True
    if re.search(r"\.(bak|old|tmp)[0-9]+$", baixo):
        return True  # x.bak2/old2/tmp1 e backup numerado
    # auth como palavra/separador/digito/plural, prefixo qualquer
    # (v3.0.9): auths/auth2/myauth barram; author/authentic sobem
    # (letra apos auth que nao e s final/digito/separador).
    if re.search(r"auth(?:[0-9]|s(?:[0-9]|[^a-z]|$)|[^a-z]|$)",
                 baixo):
        # auth com qualquer separador nao-letra (espaco, (, #,
        # +, ., _, -) barra: auth dados.txt/auth (1).txt/auth#1/
        # auth+foo; author/authentic/authstuff sobem (letra colada).
        return True
    if re.search(r"env(?:[0-9]|s(?:[0-9]|[^a-z]|$)|[^a-z]|$)",
                 baixo) and not re.match(
            r"env\.(mp3|png|jpg|jpeg|webp|gif|ico|svg)$", baixo):
        # env.local/ENV.production/env-foo/env_foo/env1/envs/
        # dotenv/meuenv barram; env.mp3 exato e environment sobem
        return True
    if "netrc" in baixo or "envrc" in baixo:
        return True
    if re.match(r"(grade|programacao)-[0-9].*\.js$", baixo):
        return True  # backup datado solto fora de backups/
    # Bloco forte, antes da midia legitima (ordem do .gitignore).
    # .env com ponto antes: config.env/prod.env.local/.env
    # barram (env.txt ja barrou acima, igual ao .gitignore).
    if re.search(r"\.env(\.|$)", baixo) or \
            baixo.endswith(".envrc"):
        return True
    if re.search(r"\.(key|pem|p12|pfx)(\.|$)", baixo):
        return True
    if any(toco in baixo for toco in
           ("id_rsa", "id_ed25519", "id_ecdsa", "id_dsa")):
        return True
    if baixo.endswith(_BARRADO_EXT_OK):
        return False
    if re.match(r"manua(?:l|is)s?(?:\.(?:txt|docx|doc).*|"
                r"[^a-z.].*\.(?:txt|docx|doc).*)$", baixo) \
            or re.match(
            r"passo[ _-]a[ _-]passo(?:\.txt.*|[^a-z.].*\.txt.*)$",
            baixo):
        # MANUAL.txt com espaco/sufixo, MANUAL (1).txt,
        # MANUAL-copia.txt, MANUAL2.txt, passo a passo.txt;
        # MANUAL.txt.mp3 e manualidade sobem (midia acima)
        return True
    return any(toco in baixo for toco in _BARRADO_TOCOS)


def _caminho_barrado_gitignore(rel):
    """Espelho por caminho: pasta-pai barrada exclui tudo dentro,
    mesmo MP3 (segredo/musica.mp3, senha/x.txt, Backups/x.js,
    musicas/.github/y.js nao sobem nem contam). Unico .github
    que sobe e o workflow da raiz; .gitignore sobe (conta)."""
    partes = [p for p in rel.split("/") if p]
    if not partes:
        return True
    if any(p.lower() == ".git" for p in partes):
        # Componente .git (arquivo, pasta ou symlink) o git add
        # recusa/nao stageia, mesmo sem padrao no .gitignore
        # (check-ignore nao nomeia; staged e a prova, v3.1.1).
        return True
    if partes == [".github", "workflows", "gerar-grade.yml"]:
        return False
    if partes[-1].lower() == ".gitignore" and partes != [".gitignore"]:
        return True  # aninhado ou outra caixa nao sobe; so o da raiz
    if partes[-1].lower() in (".github", "__pycache__"):
        return True  # .github/__pycache__ arquivo ou symlink nao sobe
    for parte in partes[:-1]:
        baixo = parte.lower()
        if baixo in (".git", ".github", "__pycache__", ".gitignore"):
            return True
        # Padrao sem barra casa pasta tambem: pasta.zip/,
        # manual.txt/, config.env/, confidenciais-pasta/ e
        # backup-2026/ excluem tudo dentro (git nao re-inclui
        # filho de pasta excluida, nem MP3). Pasta com nome de
        # midia+segredo (senhas.mp3/, token.png/, MANUAL.txt.mp3/,
        # env.mp3/) barra o CONTEUDO (v3.2.0, bloco /** do
        # .gitignore): a negacao devolve o arquivo token.mp3,
        # nao o texto dentro de pasta com esse nome.
        if baixo.endswith(_BARRADO_EXT_OK) and (
                any(toco in baixo for toco in _BARRADO_TOCOS)
                or re.match(r"manua(?:l|is)s?(?:\.(?:txt|docx|doc).*|"
                            r"[^a-z.].*\.(?:txt|docx|doc).*)$", baixo)
                or re.match(r"passo[ _-]a[ _-]passo(?:\.txt.*|"
                            r"[^a-z.].*\.txt.*)$", baixo)
                or re.match(r"env\..*$", baixo)
                or re.match(r"(?:grade|programacao)-[0-9].*\.js.*$",
                            baixo)):
            return True
        if _nome_barrado_gitignore(parte):
            return True
    return _nome_barrado_gitignore(partes[-1])


def _tamanho_link(caminho):
    """Bytes que o Git guarda de um symlink: o texto do alvo
    (o link), nunca o conteudo do alvo (v3.1.1, conferido com
    git real: staged = len(alvo) p/ link de arquivo e de
    pasta). Junction sem readlink legivel cai p/ o lstat."""
    try:
        return len(os.fsencode(os.readlink(caminho)))
    except OSError:
        try:
            return os.lstat(caminho).st_size
        except OSError:
            return 0


def _tamanho_site(base):
    """Tamanho do que sobe no Git (v3.1.2): espelha o .gitignore
    REAL da raiz (matcher wildmatch, padroes aninhados no escopo
    da pasta igual ao Git), nao a promessa do pacote.

    .gitignore ausente/outra caixa/pasta/ilegivel = sem padroes:
    conta tudo que o git add -A levaria (senha/.env/MANUAL
    inclusive) e o Resumo avisa nomeando. Divergente conta pelo
    arquivo como esta. Repo embutido (pasta com .git dentro)
    conta 0 (gitlink sem bytes; conteudo nao sobe), componente
    .git idem. Symlink conta o link (len do alvo), nunca o alvo
    nem o interior; link barrado pelos padroes nao conta."""
    base = Path(base)
    estado = _estado_gitignore_raiz(base)
    # Precedencia Git (v3.1.5): info/exclude primeiro,
    # .gitignore da raiz depois, aninhado por ultimo (mais
    # perto decide). Rastreado (tracked) conta mesmo
    # barrado: e o staged real do git add -A.
    padroes_raiz = [("",) + padrao for padrao in
                    _padroes_gitignore(
                        _texto_exclude_global(base)[0])]
    padroes_raiz += [("",) + padrao for padrao in
                     _padroes_gitignore(_texto_info_exclude(base))]
    if estado["texto"] is not None:
        padroes_raiz += [("",) + padrao
                         for padrao in _padroes_gitignore(
                             estado["texto"])]
    rastreados, _erro_rastreados = _rastreados_git(base)
    pastas_com_rastreado = set()
    for rel_rastreado in rastreados:
        partes_r = rel_rastreado.split("/")
        for k in range(1, len(partes_r)):
            pastas_com_rastreado.add("/".join(partes_r[:k]))
    total = 0
    # Pilha: (pasta, rel, padroes ativos, pai_barrado). Pasta
    # barrada com rastreado dentro: desce SO pelo rastreado -
    # irmao nao rastreado nao stageia (git nao re-inclui filho
    # de pasta excluida), contar irmao divergia do staged
    # (v3.1.5, diff +250 no caso segredo/pista.mp3 tracked).
    pilha = [(base, "", padroes_raiz, False)]
    while pilha:
        pasta, rel_pasta, padroes, pai_barrado = pilha.pop()
        # .gitignore aninhado desta pasta vale no escopo dela
        # (a raiz ja entrou; aninhado nao sobe, mas padrao local
        # com negacao libera segredo aqui - igual ao Git real).
        if rel_pasta and not pai_barrado:
            aninhado = pasta / ".gitignore"
            if aninhado.is_file() and not _eh_link(aninhado):
                try:
                    texto_aninhado = _ler_texto_teto(
                        aninhado, 1_000_000)
                except OSError:
                    texto_aninhado = ""
                if texto_aninhado:
                    padroes = padroes + [
                        (rel_pasta,) + padrao
                        for padrao in _padroes_gitignore(
                            texto_aninhado)]
        try:
            filhos = sorted(pasta.iterdir(),
                            key=lambda f: f.name.lower())
        except OSError:
            continue
        for filho in filhos:
            rel = (rel_pasta + "/" + filho.name
                   if rel_pasta else filho.name)
            if filho.name.lower() == ".git":
                continue  # interno do Git, nunca conta
            if _eh_link(filho):
                if rel in rastreados or (not pai_barrado
                        and not _barrado_padroes(
                            padroes, rel, False)):
                    total += _tamanho_link(filho)
                continue
            try:
                eh_pasta = filho.is_dir()
            except OSError:
                eh_pasta = False
            if eh_pasta:
                if _tem_git_dentro(filho):
                    continue  # repo embutido: gitlink, 0 bytes
                barrada = pai_barrado or _barrado_padroes(
                    padroes, rel, True)
                if barrada and rel not in pastas_com_rastreado:
                    continue
                pilha.append((filho, rel, padroes, barrada))
            elif filho.is_file():
                if rel not in rastreados and (
                        pai_barrado or _barrado_padroes(
                            padroes, rel, False)):
                    continue
                try:
                    total += filho.stat().st_size
                except OSError:
                    continue
    return total


def _avisos_grade_nao_sobe(base, grade):
    """MP3 na grade que o git add -A NAO leva (v3.1.5).

    Midia com nome forte (auth.mp3/oauth.mp3/env-foo.mp3/
    config.env.mp3/id_rsa.mp3) e legitimo barrado por
    .gitignore aninhado entravam na grade, nao subiam e o
    Resumo silenciava: grade publicada referencia ausente
    no GitHub. Padroes reais (global/exclude/raiz/aninhado
    no escopo, pai barrado nao re-inclui) x arquivos da
    grade; rastreado sobe e nao avisa."""
    base = Path(base)
    arquivos_grade = set()
    mapa_arquivos = grade.get("arquivos") if isinstance(
        grade, dict) else None
    if isinstance(mapa_arquivos, dict):
        arquivos_grade.update(
            rel for rel in mapa_arquivos
            if isinstance(rel, str) and rel.lower().endswith(".mp3"))
    if not arquivos_grade:
        return []
    estado = _estado_gitignore_raiz(base)
    padroes = [("",) + pd for pd in _padroes_gitignore(
        _texto_exclude_global(base)[0])]
    padroes += [("",) + pd for pd in _padroes_gitignore(
        _texto_info_exclude(base))]
    if estado["texto"] is not None:
        padroes += [("",) + pd for pd in _padroes_gitignore(
            estado["texto"])]
    # Aninhados no escopo (pai barrado: git nem le o aninhado)
    for raiz, dirs, arquivos in os.walk(base):
        rel_raiz = Path(raiz).relative_to(base)
        dirs[:] = [d for d in dirs
                   if not _eh_link(Path(raiz) / d)
                   and d.lower() != ".git"]
        if not rel_raiz.parts:
            continue
        rel_pasta = rel_raiz.as_posix()
        if _barrado_padroes(padroes, rel_pasta, True) or any(
                _barrado_padroes(
                    padroes, "/".join(rel_pasta.split("/")[:k]),
                    True)
                for k in range(1, len(rel_pasta.split("/")))):
            dirs[:] = []
            continue
        if ".gitignore" in arquivos:
            aninhado = Path(raiz) / ".gitignore"
            if aninhado.is_file() and not _eh_link(aninhado):
                try:
                    texto_aninhado = _ler_texto_teto(
                        aninhado, 1_000_000)
                except OSError:
                    texto_aninhado = ""
                padroes += [(rel_pasta,) + pd for pd in
                            _padroes_gitignore(texto_aninhado)]
    rastreados, _erro = _rastreados_git(base)
    nao_sobem = []
    for rel in sorted(arquivos_grade):
        if rel in rastreados:
            continue
        partes_rel = rel.split("/")
        if _barrado_padroes(padroes, rel, False) or any(
                _barrado_padroes(
                    padroes, "/".join(partes_rel[:k]), True)
                for k in range(1, len(partes_rel))):
            nao_sobem.append(rel)
    if not nao_sobem:
        return []
    return [
        "%d MP3 na grade que NAO sobe(m) no git add -A "
        "(nome/pasta barrado pelo .gitignore ou aninhado): "
        "a grade publicada referencia arquivo ausente no "
        "GitHub e ele nao toca la: %s%s. Renomeie sem "
        "auth/oauth/env/segredo no nome, apague o padrao/"
        "aninhado que barra, ou tire da grade."
        % (len(nao_sobem),
           ", ".join(_nome_seguro(_curto(rel, 120))
                     for rel in nao_sobem[:6]),
           "; e mais %d" % (len(nao_sobem) - 6)
           if len(nao_sobem) > 6 else "")]


def _avisos_gerais(base, grade, resumo):
    avisos = resumo["avisos"]
    if resumo.get("_nomes_invalidos_total"):
        total_inv = resumo["_nomes_invalidos_total"]
        exemplos_inv = resumo.get("_nomes_invalidos") or []
        avisos.append(
            "%d nome(s) de arquivo/pasta com bytes que nao sao "
            "UTF-8 valido (nome quebrado, ex.: copiado de outro "
            "sistema): fora da grade, sem gravar caminho quebrado "
            "no grade.js. Renomeie com letras comuns (sem "
            "simbolo estranho) e gere de novo: %s%s"
            % (total_inv, ", ".join(exemplos_inv),
               (" ... e mais %d nome(s) invalido(s) omitido(s) "
                "neste resumo (total %d)"
                % (total_inv - len(exemplos_inv), total_inv))
               if total_inv > len(exemplos_inv) else ""))
    if resumo["total_musicas"] == 0:
        avisos.append("GRADE VAZIA: nenhuma musica valida nas pastas "
                      "(musicas/, pasta nova ou raiz). "
                      "O app vai mostrar o aviso de grade vazia.")
    for p in PASTAS_MUSICAS:
        if not grade["musicas"][p]:
            avisos.append("musicas/%s/ vazia: o bloco usa as outras pastas." % p)
    if not grade["vinhetas"]:
        avisos.append(
            "rotacao automatica de vinheta vazia (sem MP3 direto em "
            "vinhetas/ nem em vinhetas/padrao/): sem vinheta entre "
            "musicas. Subpasta de vinhetas/ nao entra sozinha.")
    caixa_div = resumo.get("_caixa_divergente") or []
    if caixa_div:
        vistos_div = []
        for rel_real, canonica in caixa_div:
            par = "%s/ (padrao: %s/)" % (rel_real, canonica)
            if par not in vistos_div:
                vistos_div.append(par)
        avisos.append(
            "pasta(s) com caixa diferente do padrao reconhecida(s) "
            "mesmo no Linux/Actions, grade apontando o caminho "
            "real: " + ", ".join(vistos_div) + ". Renomear para o "
            "padrao minusculo evita confusao no GitHub (a caixa "
            "importa no endereco) e colisao em checkout Windows "
            "se as duas caixas coexistirem - nesse caso as duas "
            "mesclam na mesma categoria.")
    for stem, arq1, arq2 in resumo.get("_hhmm_colisao", []):
        avisos.append(
            "hora-certa %s duplicado em caixas diferentes da pasta: "
            "%s e %s; vale %s. Apague/renomeie uma das pastas para "
            "uma caixa so." % (stem, arq1, arq2, arq1))
    fora_rotacao = sorted({
        k for k in grade.get("pastas", {})
        if k.lower().startswith("vinhetas/")
        and k.split("/")[1].lower() != "padrao"})
    if fora_rotacao:
        avisos.append(
            "subpasta(s) de vinhetas/ FORA da rotacao automatica "
            "(so evento/insercao): " + ", ".join(
                s + "/" for s in fora_rotacao)
            + ". Rotacao = MP3 direto em vinhetas/ + vinhetas/padrao/. "
            "Para incluir: mova para vinhetas/padrao/ ou crie "
            "insercao no config.js.")
    if resumo.get("_cauda_tag"):
        avisos.append(
            "%d MP3 com cauda/tag apos o ultimo frame (ignorado na "
            "duracao; nao quebra a grade)." % resumo["_cauda_tag"])
    if resumo.get("_hora_outros"):
        outros = resumo["_hora_outros"]
        avisos.append(
            "%d arquivo(s) em hora-certa/ fora do padrao HHMM.mp3 / "
            "sinal.mp3 / hora-00..23.mp3 (nao entra na hora certa): %s%s"
            % (len(outros), ", ".join(outros[:10]),
               " ..." if len(outros) > 10 else ""))
    if resumo.get("_hora_subpasta"):
        subs = resumo["_hora_subpasta"]
        avisos.append(
            "%d arquivo(s) em SUBPASTA de hora-certa/ nao entram "
            "como sinal/HHMM (so direto em hora-certa/ vale, para "
            "nao sobrescrever a raiz em silencio): %s%s"
            % (len(subs), ", ".join(subs[:10]),
               " ..." if len(subs) > 10 else ""))
    candidatos_sinal = resumo.get("_sinal_candidatos") or []
    if len(candidatos_sinal) > 1:
        avisos.append(
            "varios candidatos a sinal em hora-certa/: %s. Vale o "
            "primeiro pela precedencia sinal.mp3 > sinal-hora.mp3 "
            "> sinal_hora.mp3 > Hora.mp3 (%s); apague os que nao "
            "forem o sinal." % (", ".join(candidatos_sinal),
                                candidatos_sinal[0]))
    if resumo.get("_hora_mp3_sinal"):
        rel_hora = resumo.get("_hora_mp3_rel") or "hora-certa/Hora.mp3"
        if resumo.get("_sinal_legado"):
            avisos.append(
                "%s ignorado como sinal porque ja existe sinal "
                "legado (sinal.mp3/sinal-hora)." % rel_hora)
        else:
            avisos.append(
                "%s usado como SINAL da hora certa (candidato "
                "declarado): confira de ouvido se e o sinal mesmo; "
                "se nao for, ponha o arquivo certo como "
                "hora-certa/sinal.mp3 (ele tem precedencia) ou "
                "apague o %s." % (rel_hora, rel_hora))
    # Duplicados agregados com teto (v3.1.1): primeiros grupos
    # e arquivos por grupo + total exato/omitidos, sem enxurrada.
    duplicados = resumo.get("_duplicados", [])
    for grupo in duplicados[:EXEMPLOS_RESUMO_MAX]:
        mostrados = grupo[:10]
        avisos.append(
            "MP3 duplicado exato (mesmo conteudo): "
            + " = ".join(_nome_seguro(r) for r in mostrados)
            + ((" = e mais %d arquivo(s) neste grupo"
                % (len(grupo) - len(mostrados)))
               if len(grupo) > len(mostrados) else "")
            + " - confira de ouvido/nome; duplicado de hora HHMM "
            "fala a hora errada num dos nomes.")
    if len(duplicados) > EXEMPLOS_RESUMO_MAX:
        avisos.append(
            "MP3 duplicado exato: %d grupo(s) no total; mostrados "
            "os primeiros %d grupos acima e omitidos %d grupo(s) "
            "neste resumo (%d arquivo(s) duplicado(s) no total). "
            "Confira de ouvido/nome; duplicado de hora HHMM fala "
            "a hora errada num dos nomes."
            % (len(duplicados), EXEMPLOS_RESUMO_MAX,
               len(duplicados) - EXEMPLOS_RESUMO_MAX,
               sum(len(g) for g in duplicados)))
    if not grade["comerciais"]:
        avisos.append("comerciais/ vazia: marcas :15/:30/:45 ficam sem comercial.")
    hc = grade["horaCerta"]
    if not hc["sinal"] and not hc["horas"] and not hc.get("minutos"):
        avisos.append("hora-certa/ vazia: sem sinal/hora certa na virada.")
    elif not hc["sinal"]:
        avisos.append("hora-certa/ sem sinal (sinal.mp3/Hora.mp3): "
                      "so a fala da hora, sem sinal antes.")
    elif not hc["horas"] and not hc.get("minutos"):
        avisos.append("hora-certa/ so com sinal, sem fala HHMM/"
                      "hora-00..23.")
    if resumo["invalidos"]:
        avisos.append("%d MP3 invalido(s) fora da grade (ver lista)."
                      % len(resumo["invalidos"]))
    if resumo["exemplos"]:
        avisos.append("%d arquivo(s) EXEMPLO ainda nas pastas: apague-os "
                      "quando colocar o conteudo real." % resumo["exemplos"])
    total = resumo["total_tamanho"]
    if total > LIMITE_SITE:
        avisos.append("TAMANHO ACIMA DE 1 GB (%.2f GB): o GitHub Pages nao "
                      "aceita. Reduza musicas/bitrate." % (total / 1e9))
    elif total > 0.9 * LIMITE_SITE:
        avisos.append("Tamanho perto do teto de 1 GB do Pages (%.0f%%)."
                      % (100.0 * total / LIMITE_SITE))
    for nome_grande, tamanho_grande in resumo.get("arquivos_grandes", []):
        avisos.append(
            "Arquivo acima de 100 MB (%.1f MB; o GitHub recusa "
            "arquivo desse tamanho): %s"
            % (tamanho_grande / 1e6, nome_grande))
    nome, maior = resumo["maior_arquivo"]
    if not resumo.get("arquivos_grandes") and maior > 50_000_000:
        avisos.append("Arquivo grande (>50 MB), confira o bitrate: %s" % nome)


def texto_resumo(resumo, programacao=None, grade=None):
    linhas = []
    linhas.append("RESUMO DA PROGRAMACAO")
    linhas.append("-" * 56)
    nomes_contagens = list(resumo["contagens"])
    for nome in nomes_contagens[:CONTAGENS_RESUMO_MAX]:
        dur = resumo["duracoes"][nome]
        linhas.append("%-18s %4d arquivo(s)  %7.2f h  %8.2f MB" % (
            _curto(nome, 60), resumo["contagens"][nome],
            dur / 3600.0, resumo["tamanhos"][nome] / 1e6))
    if len(nomes_contagens) > CONTAGENS_RESUMO_MAX:
        linhas.append(
            "... e mais %d pasta(s) omitida(s) neste resumo "
            "(total %d pasta(s); mostradas as primeiras %d "
            "acima; totais abaixo contam todas)."
            % (len(nomes_contagens) - CONTAGENS_RESUMO_MAX,
               len(nomes_contagens), CONTAGENS_RESUMO_MAX))
    nomes = [n for n in resumo["contagens"] if n != "raiz"]
    conjunto_nomes = set(nomes)
    if any("/".join(nome.split("/")[:k]) in conjunto_nomes
           for nome in nomes
           for k in range(1, len(nome.split("/")))):
        linhas.append("(Pastas pai/filho se sobrepoem - ex.: musicas/ "
                      "contem musicas/manha/: somar as linhas acima "
                      "dobra arquivos. Os totais abaixo contam cada "
                      "arquivo uma vez.)")
    total = resumo["total_tamanho"]
    linhas.append("-" * 56)
    linhas.append("Audios fora de vinhetas/comerciais/hora-certa: "
                  "%d (periodos + pastas novas + chamadas; nao e so "
                  "musica) | Audio total: %.2f h"
                  % (resumo["total_musicas"], resumo["total_duracao"] / 3600.0))
    linhas.append("Tamanho do site: %.2f MB de 1000 MB do Pages (%.1f%%)"
                  % (total / 1e6, 100.0 * total / LIMITE_SITE))
    # Banda: 100 GB/mes (suave) -> horas de escuta no bitrate medio real.
    # audio_bytes e unico (pool pai/filho nao dobra o mesmo arquivo).
    audio_bytes = resumo.get("audio_bytes",
                             sum(resumo["tamanhos"].values()))
    if resumo["total_duracao"] > 0 and audio_bytes > 0:
        kbps = audio_bytes * 8 / resumo["total_duracao"] / 1000.0
    else:
        kbps = 80.0
    horas_banda = LIMITE_BANDA_MES * 8 / (kbps * 1000) / 3600.0
    linhas.append("Bitrate medio do audio: %.0f kbps" % kbps)
    linhas.append("Banda suave 100 GB/mes ~= %.0f horas de escuta/mes "
                  "(~%.0f ouvintes simultaneos em media, 24h)"
                  % (horas_banda, horas_banda / (30 * 24)))
    if grade is not None:
        hc = grade.get("horaCerta", {})
        sinal = hc.get("sinal") or {}
        linhas.append(
            "Hora-certa: %s | sinal: %s"
            % (resumo.get("hora_cobertura", ""),
               sinal.get("arquivo", "nenhum")))
        linhas.append(
            "Vinheta automatica (diretos + vinhetas/padrao/): %d arquivo(s)"
            % len(grade.get("vinhetas", [])))
    if resumo.get("insercoes"):
        # Teto agregado (v3.1.5): 1.000 regras nao viram linha
        # de 221 mil caracteres enterrando a saturacao.
        insercoes_txt = [_curto(item, 80)
                         for item in resumo["insercoes"]]
        mostradas_ins = insercoes_txt[:10]
        linha_ins = ("Insercoes automaticas (config.js): "
                     + "; ".join(mostradas_ins))
        if len(insercoes_txt) > len(mostradas_ins):
            linha_ins += ("; ... e mais %d regra(s) omitida(s) "
                          "nesta linha (total %d regra(s))"
                          % (len(insercoes_txt)
                             - len(mostradas_ins),
                             len(insercoes_txt)))
        linhas.append(_curto(linha_ins, 3000))
    if resumo.get("fuso_radio"):
        linhas.append("Fuso da radio (programacao ao vivo "
                      "sincronizada, igual p/ todo ouvinte): %s"
                      % resumo["fuso_radio"])
    else:
        linhas.append("Fuso da radio: NAO consegui ler com "
                      "certeza no config.js (ver aviso do "
                      "fusoRadio) - vale o que o app mostra; "
                      "nao afirmo America/Fortaleza nem outro "
                      "fuso aqui.")
    for linha_v320 in resumo.get("config_v320") or []:
        linhas.append(_curto(linha_v320, 600))
    linhas.append("Nota: o Resumo valida insercoesAutomaticas, "
                  "vinhetaACada p/ saturacao e os campos novos "
                  "v3.2.0/v3.2.1 (tipo errado avisa nomeando, "
                  "igual ao motor); nao "
                  "valida o config inteiro - o resto vale o "
                  "console do app.")
    linhas.append("Duracoes lidas: %d pelo parser proprio, %d pelo ffprobe (reserva)"
                  % (resumo["metodos"]["proprio"], resumo["metodos"]["ffprobe"]))
    if resumo.get("ffprobe_disponivel"):
        linhas.append("Conferencia ffprobe: %d arquivo(s) conferido(s), "
                      "%d divergente(s) (ver avisos)"
                      % (resumo["metodos"]["conferidos_ffprobe"],
                         resumo["metodos"]["divergentes"]))
    else:
        linhas.append("ffprobe nao encontrado neste PC: duracoes so pelo "
                      "parser proprio (lixo/truncamento avisados acima)")
    if resumo["invalidos"]:
        # Invalidos agregados com teto (v3.1.1): primeiros
        # exemplos + total exato/omitidos.
        linhas.append("")
        linhas.append("MP3 INVALIDOS (fora da grade):")
        for rel in resumo["invalidos"][:EXEMPLOS_RESUMO_MAX]:
            linhas.append("  - " + _nome_seguro(rel))
        if len(resumo["invalidos"]) > EXEMPLOS_RESUMO_MAX:
            linhas.append(
                "  - ... e mais %d MP3 invalido(s) omitido(s) "
                "neste resumo (total %d MP3 invalido(s) fora da "
                "grade)."
                % (len(resumo["invalidos"]) - EXEMPLOS_RESUMO_MAX,
                   len(resumo["invalidos"])))
    if resumo["avisos"]:
        linhas.append("")
        linhas.append("AVISOS:")
        # Prioridade (v3.1.3): saturacao e os avisos que mudam
        # a decisao (segredo sobe, automacao nao roda, .git
        # invalido, grade vazia/tamanho) nunca ficam escondidos
        # atras do teto de exibicao; ordem estavel no resto.
        def _prioritario_resumo(aviso):
            baixo = aviso.lower()
            return ("saturacao" in baixo
                    or "ineficaz" in baixo
                    or "automacao nao roda" in baixo
                    or "invalido/quebrado" in baixo
                    or "caixa errada" in baixo
                    or "grade vazia" in baixo
                    or "tamanho acima" in baixo
                    or "repo embutido" in baixo
                    or ".gitignore da raiz" in baixo)
        # Saturacao PRIMEIRO de todos (v3.1.5): nem 80
        # prioritarios escondem a saturacao atras do teto.
        avisos_ordenados = (
            [a for a in resumo["avisos"]
             if "saturacao" in a.lower()]
            + [a for a in resumo["avisos"]
               if "saturacao" not in a.lower()
               and _prioritario_resumo(a)]
            + [a for a in resumo["avisos"]
               if not _prioritario_resumo(a)])
        for aviso in avisos_ordenados[:AVISOS_RESUMO_EXIBIDOS_MAX]:
            linhas.append("  ! " + _curto(aviso, 1200))
        if len(avisos_ordenados) > AVISOS_RESUMO_EXIBIDOS_MAX:
            omitidos = avisos_ordenados[
                AVISOS_RESUMO_EXIBIDOS_MAX:]
            linhas.append(
                "  ! ... e mais %d aviso(s) omitido(s) neste "
                "resumo (total %d aviso(s); mostrados %d acima, "
                "prioritarios primeiro%s)."
                % (len(omitidos), len(avisos_ordenados),
                   AVISOS_RESUMO_EXIBIDOS_MAX,
                   "; saturacao incluida acima"
                   if any("saturacao" in a.lower()
                          for a in avisos_ordenados[
                              :AVISOS_RESUMO_EXIBIDOS_MAX])
                   else ""))
    if programacao is not None:
        linhas.append("")
        linhas.append(texto_programacao(programacao, grade))
    # Nunca surrogate solto no texto (print/GUI nao crasham).
    return _nome_seguro("\n".join(linhas))


# --------------------------------------------------------------------- gerar
class GradeVaziaError(ValueError):
    """Geracao recusada: nenhuma musica valida. grade.js nao e tocado."""

    def __init__(self, mensagem, resumo=None):
        super().__init__(mensagem)
        self.resumo = resumo


def _gravar_atomico(destino, conteudo):
    """Grava texto com tmp seguro (mkstemp) + troca atomica.

    O tmp tem nome unico criado pelo sistema (nunca segue atalho/link
    plantado com nome fixo); erro de disco/permissao apaga o tmp -
    nunca sobra .tmp orfao para subir junto ao GitHub.
    """
    destino = Path(destino)
    # Codifica ANTES do tmp (v3.1.1): surrogate solto falha aqui,
    # sem tmp orfao e sem tocar no destino.
    dados = conteudo.encode("utf-8")
    fd, temporario = tempfile.mkstemp(
        dir=str(destino.parent), prefix=destino.name + ".",
        suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as arquivo:
            arquivo.write(dados)
            arquivo.flush()
            os.fsync(arquivo.fileno())
        os.replace(temporario, destino)
    except BaseException:
        try:
            os.unlink(temporario)
        except OSError:
            pass
        raise


def _backup_datado(base, destino, prefixo, extensao=".js"):
    """Copia destino para backups/<prefixo>-<data-hora-micros>.js.

    Nome unico com microssegundos e contador: duas geracoes no mesmo
    segundo NUNCA sobrescrevem o backup anterior. Copia via tmp
    seguro (mkstemp) e nome final exclusivo (os.link); erro apaga o
    tmp. backups/ atalho/link: recusa nomeando (nao grava fora).
    """
    base = Path(base)
    pasta_backup = base / "backups"
    if _eh_link(pasta_backup):
        raise OSError(
            "backups/ e atalho/link (symlink/junction): backup "
            "recusado para nao gravar fora do projeto. Copie a pasta "
            "de verdade para dentro do projeto.")
    pasta_backup.mkdir(exist_ok=True)
    if _eh_link(pasta_backup):
        raise OSError("backups/ e atalho/link: backup recusado.")
    carimbo = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    contador = 1
    while True:
        nome = ("%s-%s%s" % (prefixo, carimbo, extensao)
                if contador == 1
                else "%s-%s-%d%s" % (prefixo, carimbo, contador,
                                     extensao))
        backup = pasta_backup / nome
        contador += 1
        if backup.exists() or _eh_link(backup):
            continue
        fd, temporario = tempfile.mkstemp(
            dir=str(pasta_backup), prefix=".backup-", suffix=".tmp")
        try:
            with os.fdopen(fd, "wb") as saida, \
                    open(destino, "rb") as entrada:
                shutil.copyfileobj(entrada, saida)
                saida.flush()
                os.fsync(saida.fileno())
            try:
                os.link(temporario, backup)  # exclusivo: nao sobrescreve
            except FileExistsError:
                os.unlink(temporario)
                continue
            except OSError:
                if backup.exists():
                    os.unlink(temporario)
                    continue
                os.replace(temporario, backup)
            else:
                os.unlink(temporario)
        except BaseException:
            try:
                os.unlink(temporario)
            except OSError:
                pass
            raise
        try:
            shutil.copystat(destino, backup)
        except OSError:
            pass
        return backup


def _tem_chave_proto(valor):
    """Alguma chave "__proto__" em qualquer nivel do dict?"""
    pilha = [valor]
    while pilha:
        atual = pilha.pop()
        if isinstance(atual, dict):
            if "__proto__" in atual:
                return True
            pilha.extend(atual.values())
        elif isinstance(atual, (list, tuple)):
            pilha.extend(atual)
    return False


def _json_grade(grade):
    """grade.js como literal JS seguro (v3.1.0).

    Sem chave "__proto__", byte a byte igual ao
    json.dumps(indent=1) de sempre. Com pasta __proto__/ (ou
    musicas/__proto__/), o literal JSON "\"__proto__\": [...]"
    NAO cria chave propria no JS: mexe no prototipo do objeto e
    a pasta some do app/motor. A chave computada
    ["__proto__"]: [...] cria chave propria, sem poluicao.
    constructor/ nao precisa: "\"constructor\": [...]" ja e
    chave propria que sombreia a herdada."""
    if not _tem_chave_proto(grade):
        return json.dumps(grade, ensure_ascii=False, indent=1)

    def rec(valor, nivel):
        if isinstance(valor, dict):
            if not valor:
                return "{}"
            recuo = " " * (nivel + 1)
            itens = []
            for chave, filho in valor.items():
                if chave == "__proto__":
                    texto_chave = '["__proto__"]'
                else:
                    texto_chave = json.dumps(chave,
                                             ensure_ascii=False)
                itens.append(recuo + texto_chave + ": "
                             + rec(filho, nivel + 1))
            return "{\n" + ",\n".join(itens) + "\n" \
                + " " * nivel + "}"
        if isinstance(valor, (list, tuple)):
            if not valor:
                return "[]"
            recuo = " " * (nivel + 1)
            itens = [recuo + rec(filho, nivel + 1)
                     for filho in valor]
            return "[\n" + ",\n".join(itens) + "\n" \
                + " " * nivel + "]"
        return json.dumps(valor, ensure_ascii=False)

    return rec(grade, 0)


_RE_GRADE_PROTO_COMPUTADO = re.compile(
    r'(?m)^([ ]*)\["__proto__"\]:')
_RE_GRADE_PROTO_PLAIN = re.compile(r'(?m)^[ ]*"__proto__":')


def _grade_atual_igual(atual, grade):
    """(igual, gerado_em): grade atual == grade nova, ignorando
    geradoEm, entendendo a chave computada ["__proto__"] que
    nos mesmos geramos (v3.1.0). Grade antiga com
    "\"__proto__\":" puro NAO e igual mesmo com o mesmo
    conteudo: no JS ela nao tem a chave propria, regrava uma
    vez no formato computado e volta a ser idempotente."""
    m_atual = re.search(
        r"window\.RADIO_GRADE = (\{.*\});\s*if \(typeof module",
        atual, flags=re.S)
    if not m_atual:
        return False, None
    if _RE_GRADE_PROTO_PLAIN.search(atual):
        return False, None
    texto_json = _RE_GRADE_PROTO_COMPUTADO.sub(
        r'\1"__proto__":', m_atual.group(1))
    grade_atual = json.loads(texto_json)
    gerado_em_atual = grade_atual.pop("geradoEm", None)
    return grade_atual == grade, gerado_em_atual


def gerar_grade(base, progresso=None, cancelar=None):
    """Varre e GRAVA grade.js (backup datado do anterior). So daqui grava.

    Sem nenhuma musica valida, RECUSA levantando GradeVaziaError antes de
    qualquer escrita/backup: a grade.js anterior (boa) fica intacta.
    Cancelar durante a varredura tambem nao toca na grade anterior.
    """
    base = Path(base)
    grade, resumo = varrer(base, progresso=progresso, cancelar=cancelar)
    if cancelar is not None and cancelar():
        raise OperacaoCancelada(
            "Geracao cancelada pelo usuario; a grade.js anterior "
            "NAO foi alterada.")
    if not resumo["total_musicas"]:
        raise GradeVaziaError(
            "GRADE VAZIA: nenhuma musica valida nas pastas (musicas/, "
            "pasta nova ou raiz). Geracao recusada e a grade.js "
            "anterior NAO foi alterada. Coloque MP3 validos nas "
            "pastas de musica e gere de novo.",
            resumo=resumo)
    destino = base / "grade.js"
    # Idempotencia (Actions): grade igual a existente ignorando
    # geradoEm nao reescreve, nao cria backup e nao gera diff.
    if destino.is_file():
        try:
            if destino.stat().st_size > 64_000_000:
                raise ValueError("grade atual gigante")
            atual = destino.read_text(encoding="utf-8", errors="replace")
            igual, gerado_em_atual = _grade_atual_igual(atual, grade)
            # Cabecalho de versao antiga tambem e mudanca:
            # regrava uma vez com a versao atual (depois volta
            # a ser idempotente, sem diff a cada gerar).
            cabecalho_atual = ("Montar_Programacao.pyw " + VERSAO
                               in atual[:200])
            if igual and cabecalho_atual:
                grade["geradoEm"] = gerado_em_atual
                resumo["grade_sem_mudanca"] = True
                return grade, resumo, None
        except (OSError, ValueError, RecursionError):
            pass  # grade atual ilegivel/profunda: gera com backup
    resumo["grade_sem_mudanca"] = False
    grade["geradoEm"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conteudo = (
        "/* grade.js - GERADO por Montar_Programacao.pyw " + VERSAO
        + " em " + grade["geradoEm"] + ".\n"
        " * Nao edite na mao: coloque os MP3 nas pastas e gere de novo.\n"
        " * Blocos ficam no config.js; eventos no programacao.js. */\n"
        "window.RADIO_GRADE = " + _json_grade(grade) + ";\n"
        "if (typeof module !== \"undefined\" && module.exports) "
        "module.exports = window.RADIO_GRADE;\n")
    try:
        conteudo.encode("utf-8")
    except UnicodeEncodeError:
        # Defesa em profundidade (v3.1.1): nome invalido ja fica
        # fora na varredura; se algo escapar, recusa em portugues
        # ANTES de backup/gravar, sem traceback nem grade quebrada.
        raise GradeVaziaError(
            "GERACAO RECUSADA: nome de arquivo/pasta com bytes que "
            "nao sao UTF-8 valido entrou na grade; renomeie o "
            "arquivo/pasta com letras comuns e gere de novo. A "
            "grade.js anterior NAO foi alterada.",
            resumo=resumo)
    backup = None
    if destino.is_file():
        backup = _backup_datado(base, destino, "grade")
    if cancelar is not None and cancelar():
        raise OperacaoCancelada(
            "Geracao cancelada pelo usuario; a grade.js anterior "
            "NAO foi alterada.")
    _gravar_atomico(destino, conteudo)  # nunca grade pela metade
    return grade, resumo, backup


# ------------------------------------------------- programacao (eventos)
# Eventos por horario com sequencia de passos na ordem escolhida, salvos
# em programacao.js (legivel, vai para o GitHub junto do app). Editar na
# GUI nao grava nada: so "Salvar programacao" grava, com backup datado,
# troca atomica e validacao fail-closed nomeando evento/passo errado.
TIPOS_PASSO = ("pasta", "arquivo", "sinal", "hora-certa", "vinheta",
               "comercial")
DIAS_NOMES = ("Dom", "Seg", "Ter", "Qua", "Qui", "Sex", "Sab")
PASTAS_CONHECIDAS = (["musicas/" + p for p in PASTAS_MUSICAS]
                     + ["vinhetas", "vinhetas/padrao", "comerciais"])


def modelo_programacao():
    """Exemplo de Jose (07:05 / 07:35), pre-carregado e editavel.

    07:05 vinhetas/padrao x1 -> sinal -> hora-certa (0705) -> manha x1 -> vinheta x1
    -> manha ate o proximo evento (regras automaticas por cima).
    07:35 comerciais x2; depois preenche com a pasta do bloco vigente.
    Apague/desative/edite a vontade: sem eventos, vale so a grade v1.1.
    """
    return {"eventos": [
        {"horario": "07:05", "nome": "Acorda (exemplo)",
         "dias": [0, 1, 2, 3, 4, 5, 6], "ativo": True,
         "inicioModo": "cortar", "janelaSegundos": 180,
         "passos": [
             {"tipo": "pasta", "pasta": "vinhetas/padrao", "quantidade": 1},
             {"tipo": "sinal", "quantidade": 1},
             {"tipo": "hora-certa", "quantidade": 1},
             {"tipo": "pasta", "pasta": "musicas/manha", "quantidade": 1},
             {"tipo": "vinheta", "quantidade": 1},
             {"tipo": "pasta", "pasta": "musicas/manha",
              "ateProximoEvento": True}]},
        {"horario": "07:35", "nome": "Comerciais (exemplo)",
         "dias": [0, 1, 2, 3, 4, 5, 6], "ativo": True,
         "inicioModo": "cortar", "janelaSegundos": 180,
         "passos": [
             {"tipo": "comercial", "quantidade": 2}]},
    ]}


class ProgramacaoInvalidaError(ValueError):
    """Salvar recusado: erros nomeando evento/passo. Nada foi gravado."""

    def __init__(self, erros):
        super().__init__("; ".join(erros))
        self.erros = list(erros)


def _normalizar_rel(caminho):
    """Caminho relativo canonico, ou None se escapar/invalido.

    "musicas//manha", "./musicas/./manha/", "musicas\\manha" e
    "/musicas/manha" viram "musicas/manha". "."/"./"/"" viram "" (raiz).
    "..", unidade "C:" e nao-texto viram None.
    """
    if not isinstance(caminho, str):
        return None
    texto = caminho.strip().replace("\\", "/")
    if re.match(r"^[A-Za-z]:", texto):
        return None
    partes = []
    for parte in texto.split("/"):
        if parte in ("", "."):
            continue
        if parte == "..":
            return None
        partes.append(parte)
    return "/".join(partes)


def _normalizar_pasta(pasta):
    """Pasta canonica: "manha"/"./manha/" -> "musicas/manha"."""
    norm = _normalizar_rel(pasta)
    if norm is None:
        return None
    if norm.lower() in PASTAS_MUSICAS:
        return "musicas/" + norm.lower()
    return norm


def _dentro_da_base(base, caminho_rel):
    """Caminho seguro dentro da pasta da radio, ou None.

    Devolve a propria base para ""/"." (quem chama decide se raiz vale).
    Link simbolico apontando para fora cai fora pelo resolve().
    """
    norm = _normalizar_rel(caminho_rel)
    if norm is None or len(norm) > 1024:
        return None
    try:
        destino = (Path(base) / norm).resolve() if norm else Path(base).resolve()
        raiz = Path(base).resolve()
    except OSError:
        return None
    if destino != raiz and raiz not in destino.parents:
        return None
    return destino


def _tem_link_simbolico(base, norm):
    """Algum componente e atalho/link/junction? (nao entra na grade)"""
    if len(str(norm)) > 1024:
        return False
    atual = Path(base)
    for parte in norm.split("/"):
        if not parte:
            continue
        atual = atual / parte
        if _eh_link(atual):
            return True
    return False


def _caminho_real_rel(base, norm):
    """Rel com a caixa real do disco, com backtracking (v3.0.4).

    "musicas/gospel" com pasta "musicas/Gospel" devolve a caixa
    real; "hora-certa/0805.mp3" acha "Hora-Certa/0805.mp3" mesmo
    se "hora-certa/" coexistir sem esse arquivo (tenta todas as
    variantes de caixa, exata primeiro). Nao achando, devolve o
    norm como veio."""
    partes = [p for p in norm.split("/") if p]
    if not partes or len(norm) > 1024 or len(partes) > 64:
        return norm

    def busca(atual, idx, reais):
        if idx == len(partes):
            return reais
        parte = partes[idx]
        try:
            filhos = list(atual.iterdir())
        except OSError:
            return None
        exatos = sorted((f for f in filhos if f.name == parte),
                        key=lambda f: f.name)
        outros = sorted(
            (f for f in filhos
             if f.name != parte and f.name.lower() == parte.lower()),
            key=lambda f: f.name.lower())
        for filho in exatos + outros:
            if idx < len(partes) - 1 and not filho.is_dir():
                continue
            achado = busca(filho, idx + 1, reais + [filho.name])
            if achado is not None:
                return achado
        return None

    reais = busca(Path(base), 0, [])
    return "/".join(reais) if reais else norm


def _resolver_pasta(base, pasta_norm):
    """Pasta canonica no disco: atalho e caixa real (v3.0.4).

    "gospel" com musicas/gospel/ no disco (e sem gospel/ na raiz,
    em qualquer caixa) vira "musicas/gospel", como "manha" vira
    "musicas/manha" mesmo se a pasta for MUSICAS/MANHA/."""
    if not pasta_norm or len(pasta_norm) > 1024:
        return pasta_norm
    if "/" not in pasta_norm and pasta_norm.lower() not in (
            "vinhetas", "comerciais", "musicas"):
        if (not _variantes_reais(base, pasta_norm)
                and _variantes_reais(base, "musicas/" + pasta_norm)):
            pasta_norm = "musicas/" + pasta_norm
    return _caminho_real_rel(base, pasta_norm)


def detectar_pastas(base):
    """Pastas que um passo pode tocar: conhecidas + novas com MP3.

    Inclui pasta so com subpastas (pool recursivo, ex.: louvores/ com
    louvores/gospel/ dentro, e musicas/ inteira). Nunca backups/,
    hora-certa/, slides/, icons/, logo/, .git/ ou .github/.
    Caixa nao duplica: Comerciais/ nao lista ao lado de comerciais/
    (a categoria conhecida canonica ja cobre as variantes)."""
    base = Path(base)
    achadas = list(PASTAS_CONHECIDAS)
    vistos = {a.lower() for a in achadas}
    # Mesma regra da varredura: link/junction e subpasta proibida
    # aninhada (.git/.github/backups) nao sao pasta de passo;
    # LEIA-ME-*.mp3 conta como audio.
    for rel in sorted(_pastas_com_mp3(base)):
        if (rel.split("/")[0].lower() in PASTAS_PROIBIDAS_PASSO
                or rel.lower() in vistos):
            continue
        vistos.add(rel.lower())
        achadas.append(rel)
    return achadas


def listar_arquivos_audio(base):
    """MP3 do projeto (relativos), para o seletor de arquivo especifico.

    Fora backups/.git/icons/logo/slides (nao entram na grade como
    arquivo), link/junction e subpasta proibida aninhada; hora-certa
    entra (sinal/hora como arquivo especifico) e LEIA-ME-*.mp3 entra
    (e audio e toca).
    """
    base = Path(base)
    saida = []
    for raiz, dirs, arquivos in os.walk(base):
        rel_raiz = Path(raiz).relative_to(base)
        dirs[:] = sorted(
            d for d in dirs
            if not _eh_link(Path(raiz) / d)
            and not _tem_surrogate(d)
            and d.lower() != ".git"
            and not _tem_git_dentro(Path(raiz) / d)
            and not (rel_raiz.parts
                     and d.lower() in PASTAS_PROIBIDAS_ANINHADAS)
            and not (not rel_raiz.parts
                     and d.lower() in TOPOS_PROIBIDOS_ARQUIVO))
        if rel_raiz.parts \
                and rel_raiz.parts[0].lower() in TOPOS_PROIBIDOS_ARQUIVO:
            continue
        for nome in sorted(arquivos):
            if _tem_surrogate(nome):
                continue  # nome invalido: fora da grade/seletor
            if Path(nome).suffix.lower() != ".mp3":
                continue
            if _eh_link(Path(raiz) / nome):
                continue
            saida.append((rel_raiz / nome).as_posix())
    return sorted(saida, key=str.lower)


def _nome_tipo(valor):
    if valor is None:
        return "null"
    if isinstance(valor, bool):
        return "true/false"
    return {dict: "objeto", list: "lista", str: "texto",
            int: "numero", float: "numero"}.get(type(valor),
                                                type(valor).__name__)



def _numero_programacao_valido(valor, minimo, maximo, inteiro=False):
    """Numero de programacao sem OverflowError (v3.1.5).

    Inteiro gigante (400 digitos do JSON) crashava
    math.isfinite/float com traceback em validar/resumo/
    gerar/GUI. Comparacao de int com int nao converte:
    fora da faixa = invalido nomeado, nunca excecao."""
    if isinstance(valor, bool):
        return False
    if inteiro:
        # 2.0/1.0 do JSON e o mesmo numero JS que 2/1
        # (v3.2.2): float integral vale, fracao nao.
        if isinstance(valor, float):
            return (math.isfinite(valor)
                    and valor.is_integer()
                    and minimo <= valor <= maximo)
        return isinstance(valor, int) and minimo <= valor <= maximo
    if isinstance(valor, int):
        return minimo <= valor <= maximo
    return (isinstance(valor, float) and math.isfinite(valor)
            and minimo <= valor <= maximo)


def _estrutura_programacao(dados):
    """(programacao_normalizada, erro). Fail-closed, nomeando o campo.

    Plantado/quebrado (evento null, passo null, horario 7:05, tipo
    errado, NaN) NAO derruba GUI/resumo: devolve erro nomeando
    evento/passo/campo e quem chama usa programacao vazia. "7:05" e
    horario valido e normaliza para "07:05". Campos opcionais
    ausentes ganham o padrao do motor (dias todos, ativo, cortar,
    janela 180); o que e semantica (pasta inexistente, nome vazio,
    colisao) continua para validar_programacao nomear ao salvar.
    """
    if not isinstance(dados, dict):
        return None, ("esperado um objeto {...}, veio %s"
                      % _nome_tipo(dados))
    desconhecidos_raiz = sorted(
        str(c) for c in dados if c != "eventos")
    if desconhecidos_raiz:
        return None, ("campo(s) desconhecido(s) %s na raiz "
                      "(so \"eventos\" vale; campo fora da "
                      "tabela seria apagado ao salvar - "
                      "corrija o nome ou apague)"
                      % ", ".join(desconhecidos_raiz[:5]))
    eventos = dados.get("eventos")
    if not isinstance(eventos, list):
        return None, ("campo \"eventos\" precisa ser uma lista, veio %s"
                      % _nome_tipo(eventos))
    if len(eventos) > EVENTOS_MAX:
        return None, ("eventos acima do teto: %d evento(s), teto "
                      "de %d (enxugue a programacao; a validacao "
                      "recusa acima do teto sem congelar)"
                      % (len(eventos), EVENTOS_MAX))
    saida = []
    dias_cortados = 0
    dias_maior = 0
    for i, evento in enumerate(eventos):
        onde = "evento %d" % (i + 1)
        if not isinstance(evento, dict):
            return None, ("%s invalido: esperado objeto, veio %s"
                          % (onde, _nome_tipo(evento)))
        desconhecidos_ev = sorted(
            str(c) for c in evento if c not in (
                "horario", "nome", "dias", "ativo",
                "inicioModo", "janelaSegundos", "passos"))
        if desconhecidos_ev:
            return None, (
                "%s: campo(s) desconhecido(s) %s (valem "
                "horario/nome/dias/ativo/inicioModo/"
                "janelaSegundos/passos; campo fora da tabela "
                "seria apagado ao salvar - corrija o nome "
                "ou apague)"
                % (onde, ", ".join(desconhecidos_ev[:5])))
        horario = evento.get("horario")
        m = (re.match(r"^([0-9]{1,2}):([0-9]{2})$", horario.strip())
             if isinstance(horario, str) else None)
        if not m or int(m.group(1)) > 23 or int(m.group(2)) > 59:
            return None, ("%s: horario invalido %s (use HH:MM, "
                          "00:00 a 23:59)"
                          % (onde, _repr_curto(horario)))
        nome = evento.get("nome", "")
        if not isinstance(nome, str):
            return None, ("%s: nome precisa ser texto, veio %s"
                          % (onde, _nome_tipo(nome)))
        dias_brutos = evento.get("dias", [0, 1, 2, 3, 4, 5, 6])
        # Dias gigante duplicado (v3.1.1): valida/deduplica em C
        # p/ 0-6 unicos, sem copiar lista de 10.000 nem repr dela.
        dias, cortado = _dias_evento(dias_brutos)
        if dias is None:
            detalhe = ("lista com %d itens" % len(dias_brutos)
                       if isinstance(dias_brutos, list)
                       and len(dias_brutos) > 7
                       else _repr_curto(dias_brutos))
            return None, ("%s: dias invalidos %s (lista de 0 a 6)"
                          % (onde, detalhe))
        if cortado:
            dias_cortados += 1
            dias_maior = max(dias_maior, len(dias_brutos))
        ativo = evento.get("ativo", True)
        if not isinstance(ativo, bool):
            return None, ("%s: ativo precisa ser true/false, veio %s"
                          % (onde, _nome_tipo(ativo)))
        modo = evento.get("inicioModo", "cortar")
        if modo not in ("cortar", "aguardar"):
            return None, ("%s: inicioModo invalido %r (cortar ou "
                          "aguardar)" % (onde, modo))
        janela = evento.get("janelaSegundos", 180)
        if not _numero_programacao_valido(
                janela, 0, 86400, inteiro=True):
            return None, ("%s: janelaSegundos invalida %s "
                          "(inteiro de 0 a 86400, tabela "
                          "canonica; fracao/negativo no motor "
                          "vale 180 e acima de 86400 corta "
                          "em 86400)"
                          % (onde, _repr_curto(janela)))
        janela = int(janela)
        passos = evento.get("passos", [])
        if not isinstance(passos, list):
            return None, ("%s: passos precisa ser uma lista, veio %s"
                          % (onde, _nome_tipo(passos)))
        if len(passos) > PASSOS_EVENTO_MAX:
            return None, ("%s: passos acima do teto: %d passo(s), "
                          "teto de %d por evento (enxugue a "
                          "sequencia)" % (onde, len(passos),
                                          PASSOS_EVENTO_MAX))
        passos_saida = []
        for j, passo in enumerate(passos):
            onde_p = "%s, passo %d" % (onde, j + 1)
            if not isinstance(passo, dict):
                return None, ("%s invalido: esperado objeto, veio %s"
                              % (onde_p, _nome_tipo(passo)))
            desconhecidos_passo = sorted(
                str(c) for c in passo if c not in (
                    "tipo", "pasta", "arquivo", "quantidade",
                    "ateProximoEvento"))
            if desconhecidos_passo:
                return None, (
                    "%s: campo(s) desconhecido(s) %s (valem "
                    "tipo/pasta/arquivo/quantidade/"
                    "ateProximoEvento; campo fora da tabela "
                    "seria apagado ao salvar - corrija o "
                    "nome ou apague)"
                    % (onde_p,
                       ", ".join(desconhecidos_passo[:5])))
            tipo = passo.get("tipo")
            if tipo not in TIPOS_PASSO:
                return None, ("%s: tipo invalido %r (pasta, arquivo, "
                              "sinal, hora-certa, vinheta ou comercial)"
                              % (onde_p, tipo))
            qtd = passo.get("quantidade", 1)
            if not _numero_programacao_valido(qtd, 1, 999, inteiro=True):
                return None, ("%s: quantidade precisa ser numero "
                              "inteiro de 1 a 999, veio %s"
                              % (onde_p, _repr_curto(qtd)))
            ate = passo.get("ateProximoEvento", False)
            if not isinstance(ate, bool):
                return None, ("%s: ateProximoEvento precisa ser "
                              "true/false, veio %s"
                              % (onde_p, _nome_tipo(ate)))
            if tipo != "pasta" and "pasta" in passo:
                return None, ("%s: campo pasta nao vale em "
                              "passo %s (seria apagado ao "
                              "salvar; apague ou troque o tipo)"
                              % (onde_p, tipo))
            if tipo != "arquivo" and "arquivo" in passo:
                return None, ("%s: campo arquivo nao vale em "
                              "passo %s (seria apagado ao "
                              "salvar; apague ou troque o tipo)"
                              % (onde_p, tipo))
            limpo = {"tipo": tipo, "quantidade": int(qtd)}
            if ate:
                limpo["ateProximoEvento"] = True
            if tipo == "pasta":
                if not isinstance(passo.get("pasta"), str):
                    return None, ("%s: pasta precisa ser texto, veio %s"
                                  % (onde_p,
                                     _nome_tipo(passo.get("pasta"))))
                limpo["pasta"] = passo["pasta"]
            if tipo == "arquivo":
                if not isinstance(passo.get("arquivo"), str):
                    return None, ("%s: arquivo precisa ser texto, "
                                  "veio %s"
                                  % (onde_p,
                                     _nome_tipo(passo.get("arquivo"))))
                limpo["arquivo"] = passo["arquivo"]
            passos_saida.append(limpo)
        saida.append({
            "horario": "%02d:%02d" % (int(m.group(1)), int(m.group(2))),
            "nome": nome, "dias": dias, "ativo": ativo,
            "inicioModo": modo, "janelaSegundos": janela,
            "passos": passos_saida})
    programacao = {"eventos": saida}
    if dias_cortados:
        # Corte agregado p/ validar/Resumo nomearem (nao grava:
        # _programacao_limpa so leva "eventos").
        programacao["_dias_cortados"] = dias_cortados
        programacao["_dias_maior_lista"] = dias_maior
    return programacao, None


def carregar_programacao(base):
    """Le programacao.js. Devolve (programacao, erro, existe).

    Sem arquivo: devolve o modelo 07:05/07:35 (ainda nao gravado).
    Arquivo ilegivel/plantado: erro nomeando o problema e programacao
    vazia (fail-closed, GUI/resumo nao quebram) - salvar por cima so
    com backup do atual, nunca em silencio nem traceback mudo.
    """
    caminho = Path(base) / "programacao.js"
    if caminho.exists() and not caminho.is_file():
        return ({"eventos": []},
                "programacao.js e uma pasta, nao um arquivo; renomeie/"
                "apague essa pasta para a ferramenta poder salvar.",
                True)
    if not caminho.is_file():
        return modelo_programacao(), None, False
    try:
        texto = _ler_texto_teto(caminho, 4_000_000)
    except (OSError, UnicodeDecodeError) as erro:
        return {"eventos": []}, "programacao.js ilegivel: %s" % _curto(str(erro), 200), True
    if len(texto) > 4_000_000:
        return ({"eventos": []},
                "programacao.js gigante (acima de 4 MB): "
                "enxugue eventos/passos; nada foi gravado.",
                True)
    # Forma literal fail-closed (v3.1.5), igual ao config:
    # so comentarios + atribuicao do objeto JSON + linha
    # module.exports do pacote. Codigo fora do literal
    # (mutacao push/assign, let/const, funcao) o app
    # EXECUTA mas a ferramenta nao le: recusar nomeando,
    # nunca validar uma programacao e tocar outra.
    sem_comentarios = []
    i = 0
    em_string = False
    while i < len(texto):
        c = texto[i]
        if em_string:
            sem_comentarios.append(c)
            if c == "\\" and i + 1 < len(texto):
                sem_comentarios.append(texto[i + 1])
                i += 2
                continue
            if c == '"':
                em_string = False
            i += 1
            continue
        if c == '"':
            em_string = True
            sem_comentarios.append(c)
            i += 1
        elif texto.startswith("/*", i):
            fim = texto.find("*/", i + 2)
            if fim < 0:
                return ({"eventos": []},
                        "programacao.js com comentario /* sem "
                        "fechar; corrija o arquivo.", True)
            sem_comentarios.append(" ")
            i = fim + 2
        elif texto.startswith("//", i):
            fim = texto.find("\n", i)
            i = len(texto) if fim < 0 else fim
        else:
            sem_comentarios.append(c)
            i += 1
    limpo = "".join(sem_comentarios)
    m = re.fullmatch(
        r'\s*(?:"use strict"\s*;\s*)?'
        r"window\.RADIO_PROGRAMACAO\s*=\s*(\{.*\})\s*;\s*"
        r'(?:if\s*\(\s*typeof module !== "undefined"\s*&&\s*'
        r"module\.exports\s*\)\s*module\.exports\s*=\s*"
        r"window\.RADIO_PROGRAMACAO\s*;\s*)?",
        limpo, re.DOTALL)
    if not m:
        if "module.exports" in limpo:
            return ({"eventos": []},
                    "programacao.js com module.exports fora da "
                    "forma do pacote (so vale, depois da "
                    "atribuicao, a linha exata if (typeof module "
                    "!== \"undefined\" && module.exports) "
                    "module.exports = "
                    "window.RADIO_PROGRAMACAO;): codigo fora do "
                    "objeto literal nao e lido pela ferramenta "
                    "e foi recusado sem gravar nada; salve pela "
                    "ferramenta.", True)
        return ({"eventos": []},
                "programacao.js fora da forma literal esperada "
                "(window.RADIO_PROGRAMACAO = {...}; e nada "
                "mais): codigo fora do objeto literal "
                "(mutacao, let/const, funcao) nao e lido pela "
                "ferramenta e foi recusado sem gravar nada; "
                "salve pela ferramenta ou deixe so a "
                "atribuicao do objeto.", True)
    try:
        dados = json.loads(m.group(1))
    except RecursionError:
        return ({"eventos": []},
                "programacao.js com JSON profundo demais "
                "(aninhamento absurdo); enxugue/corrija o "
                "arquivo, nada foi gravado.", True)
    except ValueError as erro:
        return {"eventos": []}, "programacao.js com JSON invalido: %s" % _curto(str(erro), 200), True
    programacao, erro_estrutura = _estrutura_programacao(dados)
    if erro_estrutura:
        return ({"eventos": []},
                "programacao.js invalido: " + erro_estrutura
                + ". Nada foi gravado; corrija o arquivo ou salve uma "
                  "programacao nova por cima (o atual vai para "
                  "backups/).", True)
    return programacao, None, True


def _eh_arquivo(caminho):
    try:
        return Path(caminho).is_file()
    except OSError:
        return False


def _rotulo_evento(evento, indice):
    nome = _curto(str(evento.get("nome") or "").strip(), 80) \
        if isinstance(evento, dict) else ""
    horario = _curto(str(evento.get("horario") or "?").strip(), 20) \
        if isinstance(evento, dict) else "?"
    return "Evento %d (%s %s)" % (indice + 1, horario, nome or "sem nome")


def _motivo_pasta_proibida(topo):
    return {
        "backups": "backups/ nao vai para o GitHub (so guarda copias)",
        "hora-certa": "hora-certa/ nao e pasta de rotacao; use o "
                      "passo Sinal de hora ou Hora certa",
        "slides": "slides/ e de imagens da tela, nao de audio",
        "icons": "icons/ e de icones do app, nao de audio",
        "logo": "logo/ e da logo, nao de audio",
        ".git": ".git/ e interno do Git, nao de audio",
    }.get(topo, "pasta fora da programacao")


def _agregar_com_teto(itens, rotulo):
    """Primeiros exemplos verbatim + 1 linha com total exato e
    omitidos (v3.1.2): validar/Resumo/GUI/workflow nunca inundam
    com milhares de linhas; rc (lista nao vazia) preservado."""
    itens = list(itens)
    if len(itens) <= ERROS_EXEMPLOS_MAX:
        return itens
    mostrados = itens[:ERROS_EXEMPLOS_MAX - 1]
    mostrados.append(
        "... e mais %d %s omitido(s) nesta lista (total %d %s; "
        "mostrados os primeiros %d exemplos acima). Corrija os "
        "mostrados e valide de novo para ver os seguintes."
        % (len(itens) - len(mostrados), rotulo, len(itens), rotulo,
           len(mostrados)))
    return mostrados


def _pares_eventos(ativos):
    """(total_mesmo, exemplos_mesmo, total_perto, exemplos_perto)
    sem enumerar pares (v3.1.2): agrupa por horario e mascara de
    dias (128 mascaras) e conta combinatoriamente; exemplos com
    teto a partir dos primeiros indices de cada grupo. 1.000
    eventos no mesmo horario = 499.500 pares contados em O(n),
    nao 499.500 linhas/64 MB de saida."""
    grupos = {}  # minutos -> {mascara: [indices]}
    for idx, (minutos, dias, _rotulo) in enumerate(ativos):
        mascara = 0
        for dia in dias:
            mascara |= 1 << dia
        grupos.setdefault(minutos, {}).setdefault(
            mascara, []).append(idx)

    def contar(grupo_a, grupo_b, mesmo_grupo, virada=False):
        total = 0
        exemplos = []
        mascaras_a = sorted(grupo_a)
        mascaras_b = sorted(grupo_b)
        for ma in mascaras_a:
            for mb in mascaras_b:
                if mesmo_grupo and mb < ma:
                    continue
                if virada:
                    # 23:58 de um dia x 00:02 do dia SEGUINTE
                    # (v3.1.3): mascara de A deslocada um dia.
                    deslocada = ((ma << 1) | (ma >> 6)) & 0x7F
                    if not deslocada & mb:
                        continue
                elif not ma & mb:
                    continue
                lista_a = grupo_a[ma]
                lista_b = grupo_b[mb]
                if mesmo_grupo and ma == mb:
                    total += len(lista_a) * (len(lista_a) - 1) // 2
                    candidatos = [(lista_a[i], lista_a[j])
                                  for i in range(min(6, len(lista_a)))
                                  for j in range(i + 1,
                                                 min(6, len(lista_a)))]
                else:
                    total += len(lista_a) * len(lista_b)
                    candidatos = [(a, b) for a in lista_a[:6]
                                  for b in lista_b[:6] if a != b]
                for a, b in candidatos:
                    if a > b:
                        a, b = b, a
                    if (a, b) not in exemplos:
                        exemplos.append((a, b))
        exemplos.sort()
        return total, exemplos[:5]

    total_mesmo = 0
    exemplos_mesmo = []
    total_perto = 0
    exemplos_perto = []
    for minutos in sorted(grupos):
        total, exemplos = contar(grupos[minutos], grupos[minutos],
                                 True)
        total_mesmo += total
        exemplos_mesmo.extend(exemplos)
        for delta in (1, 2, 3, 4):
            virada = minutos + delta >= 1440
            outro = grupos.get((minutos + delta) % 1440)
            if not outro:
                continue
            total, exemplos = contar(grupos[minutos], outro,
                                     False, virada=virada)
            total_perto += total
            exemplos_perto.extend(exemplos)
    exemplos_mesmo = sorted(set(exemplos_mesmo))[:5]
    exemplos_perto = sorted(set(exemplos_perto))[:5]
    return total_mesmo, exemplos_mesmo, total_perto, exemplos_perto


def validar_programacao(programacao, base, progresso=None, cancelar=None):
    """(erros, avisos). Erro = nao salva, nomeando evento/passo.

    Passo morto nao salva em silencio: pasta proibida (backups/
    hora-certa/slides/icons/logo/.git, inclusive subpasta proibida
    aninhada musicas/.git), atalho/link/junction, pasta so com MP3
    invalido e arquivo especifico invalido/proibido sao ERRO
    nomeando o passo - coerente com a varredura da grade.
    Pasta vazia (sem MP3 nela nem nas subpastas) e AVISO: salva, mas
    o passo e pulado ate colocar audio - nunca cai para todas as
    musicas. Pasta so com subpastas com MP3 vale (pool recursivo).
    Caminhos normalizam: "musicas//manha" e "./musicas/./manha/"
    valem e gravam como "musicas/manha". LEIA-ME-*.mp3 e audio.
    Evento INATIVO: a ESTRUTURA sempre valida (horario, nome, dias,
    ativo, modo, janela, sequencia, tipo/quantidade/formato do
    passo) e erro de estrutura RECUSA salvar nomeando, mesmo
    inativo - nunca grava programacao.js que a propria ferramenta
    nao rele (ex.: inativo 25:99). O CONTEUDO do inativo (pasta/
    arquivo inexistente, proibido, link, invalido) nao bloqueia
    salvar os ativos: vira AVISO nomeando, preservado como veio e
    relendo igual; ao ativar, volta a ser erro.
    Avisos de duracao dos arquivos conferidos sao preservados.
    progresso(feitos, total, nome) por passo; cancelar() True
    levanta OperacaoCancelada. Teto (v3.1.3): acima de
    EVENTOS_MAX/PASSOS_EVENTO_MAX/PASSOS_TOTAL_MAX recusa
    nomeando total/teto e valida so ate o teto (1.000 eventos
    valida rapido e agregado); validacao lenta (>2s) avisa o
    tempo gasto nomeando eventos/passos.
    """
    _inicio_validacao = time.monotonic()
    base = Path(base)
    erros, avisos = [], []
    eventos = (programacao.get("eventos")
               if isinstance(programacao, dict) else None)
    if not isinstance(eventos, list):
        return ["Programacao sem a lista de eventos."], avisos
    total_eventos_bruto = len(eventos)
    total_passos_bruto = sum(
        len(e.get("passos")) for e in eventos
        if isinstance(e, dict) and isinstance(e.get("passos"), list))
    maior_passos_evento = max(
        [len(e.get("passos")) for e in eventos
         if isinstance(e, dict)
         and isinstance(e.get("passos"), list)] or [0])
    if total_eventos_bruto > EVENTOS_MAX:
        erros.append(
            "Programacao acima do teto de eventos: %d evento(s), "
            "teto de %d (validacao conferiu os primeiros %d; "
            "enxugue a programacao e valide de novo)."
            % (total_eventos_bruto, EVENTOS_MAX, EVENTOS_MAX))
        eventos = eventos[:EVENTOS_MAX]
    if maior_passos_evento > PASSOS_EVENTO_MAX:
        erros.append(
            "Evento com passos acima do teto: maior sequencia "
            "com %d passo(s), teto de %d por evento (validacao "
            "conferiu os primeiros %d passos de cada evento; "
            "enxugue a sequencia)."
            % (maior_passos_evento, PASSOS_EVENTO_MAX,
               PASSOS_EVENTO_MAX))
    if total_passos_bruto > PASSOS_TOTAL_MAX:
        erros.append(
            "Programacao acima do teto de passos: %d passo(s) "
            "no total, teto de %d (enxugue eventos/passos e "
            "valide de novo)."
            % (total_passos_bruto, PASSOS_TOTAL_MAX))
    ativos = []
    cache_pasta = {}
    # Caches locais (v3.1.2): 1.000 passos sinal/hora nao relistam
    # hora-certa/ (centenas de HHMM) a cada evento.
    _cache_variantes = {}
    _cache_real = {}

    def variantes_cache(canonica):
        if canonica not in _cache_variantes:
            _cache_variantes[canonica] = _variantes_reais(
                base, canonica)
        return _cache_variantes[canonica]

    def real_cache(rel):
        if rel not in _cache_real:
            _cache_real[rel] = _caminho_real_rel(base, rel)
        return _cache_real[rel]
    # Teto TOTAL trunca ANTES de validar (v3.1.5): valida so
    # os primeiros PASSOS_TOTAL_MAX passos (na ordem), o
    # resto e omitido com aviso de corte - acima do teto ja
    # e erro, nada salva, e a validacao nao demora pelo
    # excedente. Estrutura do evento continua conferida.
    total_passos = min(PASSOS_TOTAL_MAX, sum(
        min(len(e.get("passos")), PASSOS_EVENTO_MAX)
        for e in eventos
        if isinstance(e, dict) and isinstance(e.get("passos"), list)))
    passos_restantes = [PASSOS_TOTAL_MAX]
    passos_omitidos_teto = [0]
    feitos_passos = [0]
    _cache_resolver = {}
    _cache_link = {}
    _cache_repo = {}
    _cache_sinal = {}

    def resolver_cache(pasta_norm):
        if pasta_norm not in _cache_resolver:
            _cache_resolver[pasta_norm] = _resolver_pasta(
                base, pasta_norm)
        return _cache_resolver[pasta_norm]

    def link_cache(rel):
        if rel not in _cache_link:
            _cache_link[rel] = _tem_link_simbolico(base, rel)
        return _cache_link[rel]

    def repo_cache(rel):
        if rel not in _cache_repo:
            _cache_repo[rel] = _repo_embutido_de(base, rel)
        return _cache_repo[rel]

    def avisos_duracao(rel, leitura):
        for aviso in leitura["avisos"]:
            avisos.append(rel + ": " + aviso)

    def progresso_para(rel):
        """Progresso dentro do arquivo conferido (passo fracionado)."""
        if not progresso:
            return None
        feitos_base = max(feitos_passos[0] - 1, 0)

        def _cb(posicao, tamanho_total):
            if tamanho_total:
                fracao = posicao / tamanho_total
                progresso(feitos_base + fracao,
                          max(total_passos, 1),
                          "%s (%d%% do arquivo)"
                          % (rel, round(fracao * 100)))
        return _cb

    def estado_pasta(destino):
        """(qtd_mp3, tem_valido, invalidos, excluidos_fora_da_grade).

        MP3 atalho/link ou em subpasta proibida aninhada nao conta
        (fora da grade, como na varredura) e volta nomeado em
        excluidos. Avisos de duracao dos arquivos lidos entram nos
        avisos da validacao (salvar nao descarta).
        """
        chave = str(destino)
        if chave in cache_pasta:
            return cache_pasta[chave]
        mp3s, excluidos = [], []
        for caminho in _arquivos(destino, base=base):
            if caminho.suffix.lower() != ".mp3":
                continue
            rel = (caminho.relative_to(base).as_posix()
                   if caminho.is_relative_to(base) else caminho.name)
            if _motivo_fora_da_grade(base, rel):
                excluidos.append(rel)
            else:
                mp3s.append(caminho)
        # Link/subpasta proibida/nome invalido que _arquivos nem
        # lista: nomeia (seguro, sem surrogate no aviso).
        for raiz, dirs, arquivos in os.walk(destino):
            for nome_dir in list(dirs):
                caminho_dir = Path(raiz) / nome_dir
                rel_dir = (caminho_dir.relative_to(base).as_posix()
                           if caminho_dir.is_relative_to(base)
                           else nome_dir)
                if nome_dir.lower() == ".git":
                    # Interior do .git/.GIT nao e audio; o estado
                    # (valido/invalido) o Resumo nomeia (v3.1.3).
                    dirs.remove(nome_dir)
                elif _tem_surrogate(nome_dir):
                    excluidos.append(_nome_seguro(rel_dir) + "/")
                    dirs.remove(nome_dir)
                elif _eh_link(caminho_dir) or (
                        Path(raiz) != destino
                        and nome_dir.lower()
                        in PASTAS_PROIBIDAS_ANINHADAS) or (
                        Path(raiz) == destino
                        and nome_dir.lower()
                        in PASTAS_PROIBIDAS_ANINHADAS):
                    if any(f.lower().endswith(".mp3")
                           for f in arquivos) or True:
                        excluidos.append(_nome_seguro(rel_dir) + "/")
                    dirs.remove(nome_dir)
            for nome_arq in arquivos:
                if nome_arq.lower().endswith(".mp3") and (
                        _eh_link(Path(raiz) / nome_arq)
                        or _tem_surrogate(nome_arq)):
                    caminho_arq = Path(raiz) / nome_arq
                    excluidos.append(_nome_seguro(
                        caminho_arq.relative_to(base).as_posix()
                        if caminho_arq.is_relative_to(base)
                        else nome_arq))
        invalidos = []
        tem_valido = False
        for caminho in mp3s:
            if cancelar is not None and cancelar():
                raise OperacaoCancelada(
                    "Validacao cancelada pelo usuario; nada foi "
                    "gravado.")
            rel = (caminho.relative_to(base).as_posix()
                   if caminho.is_relative_to(base) else caminho.name)
            leitura = duracao_mp3(
                caminho, cancelar=cancelar,
                progresso_arquivo=progresso_para(rel))
            avisos_duracao(rel, leitura)
            if leitura["duracao"]:
                tem_valido = True
                break
            invalidos.append(rel)
        resultado = (len(mp3s), tem_valido, invalidos,
                     sorted(set(excluidos)))
        cache_pasta[chave] = resultado
        return resultado
    estruturais = set()  # indices em erros: estrutura (sempre erro)
    dias_cortados = 0
    dias_maior = 0
    if isinstance(programacao, dict):
        # Corte ja feito ao carregar (_estrutura_programacao).
        try:
            dias_cortados = int(programacao.get("_dias_cortados")
                                or 0)
            dias_maior = int(programacao.get("_dias_maior_lista")
                             or 0)
        except (TypeError, ValueError):
            dias_cortados = dias_maior = 0

    def erro_evento(mensagem, estrutural=False):
        if estrutural:
            estruturais.add(len(erros))
        erros.append(mensagem)

    for i, evento in enumerate(eventos):
        rotulo = _rotulo_evento(evento, i)
        if not isinstance(evento, dict):
            erro_evento(rotulo + ": evento invalido.")
            continue
        inicio_erros = len(erros)
        horario_bruto = evento.get("horario")
        horario = (horario_bruto.strip()
                   if isinstance(horario_bruto, str) else "")
        m = re.match(r"^([0-9]{1,2}):([0-9]{2})$", horario)
        if not m or int(m.group(1)) > 23 or int(m.group(2)) > 59:
            erro_evento(rotulo + ": horario invalido %s (use HH:MM, "
                         "00:00 a 23:59)." % _repr_curto(horario_bruto),
                        estrutural=True)
            minutos = None
        else:
            minutos = int(m.group(1)) * 60 + int(m.group(2))
        nome_bruto = evento.get("nome")
        nome = nome_bruto.strip() if isinstance(nome_bruto, str) else ""
        if not isinstance(nome_bruto, str):
            erro_evento(rotulo + ": nome precisa ser texto, veio %s."
                         % _nome_tipo(nome_bruto), estrutural=True)
        elif not nome:
            erro_evento(rotulo + ": nome do bloco/programa vazio.", estrutural=True)
        elif len(nome) > 80:
            erro_evento(rotulo + ": nome com mais de 80 caracteres.", estrutural=True)
        elif _tem_surrogate(nome_bruto):
            erro_evento(rotulo + ": nome com caractere invalido "
                         "(surrogate solto, nao grava em UTF-8); "
                         "renomeie o evento com letras comuns.",
                        estrutural=True)
        dias_brutos = evento.get("dias")
        dias, cortado = _dias_evento(dias_brutos)
        if cortado:
            dias_cortados += 1
            dias_maior = max(dias_maior, len(dias_brutos))
        if not dias:
            erro_evento(rotulo + ": dias da semana invalidos "
                         "(marque pelo menos um dia).", estrutural=True)
            dias = []
        if evento.get("inicioModo", "cortar") not in ("cortar", "aguardar"):
            erro_evento(rotulo + ": inicio invalido (cortar ou aguardar).", estrutural=True)
        if not isinstance(evento.get("ativo", True), bool):
            erro_evento(rotulo + ": ativo precisa ser true/false.", estrutural=True)
        janela = evento.get("janelaSegundos", 180)
        if not _numero_programacao_valido(
                janela, 0, 86400, inteiro=True):
            erro_evento(rotulo + ": janela de aguardar invalida "
                         "%s (inteiro de 0 a 86400 segundos; "
                         "fracao no motor vale 180)."
                         % _repr_curto(janela),
                        estrutural=True)
        passos = evento.get("passos")
        if not isinstance(passos, list) or not passos:
            erro_evento(rotulo + ": sequencia vazia "
                         "(adicione pelo menos um passo).", estrutural=True)
            passos = []
        passos = passos[:PASSOS_EVENTO_MAX]
        if len(passos) > passos_restantes[0]:
            passos_omitidos_teto[0] += (
                len(passos) - max(passos_restantes[0], 0))
            passos = passos[:max(passos_restantes[0], 0)]
        passos_restantes[0] -= len(passos)
        ate_proximo = [j for j, p in enumerate(passos)
                       if isinstance(p, dict) and p.get("ateProximoEvento")]
        if len(ate_proximo) > 1:
            erro_evento(rotulo + ": mais de um passo \"ate o proximo "
                         "evento\"; deixe so um, no fim da sequencia.", estrutural=True)
        elif ate_proximo and ate_proximo[0] != len(passos) - 1:
            erro_evento(rotulo + ", passo %d: \"ate o proximo evento\" "
                         "precisa ser o ULTIMO passo (os seguintes "
                         "nunca tocariam)." % (ate_proximo[0] + 1), estrutural=True)
        for j, passo in enumerate(passos):
            try:
                onde = "%s, passo %d" % (rotulo, j + 1)
                feitos_passos[0] += 1
                if cancelar is not None and cancelar():
                    raise OperacaoCancelada(
                        "Validacao cancelada pelo usuario; nada foi "
                        "gravado.")
                if progresso:
                    progresso(feitos_passos[0], max(total_passos, 1), onde)
                if not isinstance(passo, dict) or passo.get("tipo") not in TIPOS_PASSO:
                    erro_evento(onde + ": tipo de passo invalido %r."
                                 % (passo.get("tipo") if isinstance(passo, dict) else passo,), estrutural=True)
                    continue
                tipo = passo["tipo"]
                qtd = passo.get("quantidade", 1)
                if not _numero_programacao_valido(
                        qtd, 1, 999, inteiro=True):
                    erro_evento(onde + ": quantidade invalida %s "
                                 "(inteiro de 1 a 999)."
                                 % _repr_curto(qtd), estrutural=True)
                if ("ateProximoEvento" in passo
                        and not isinstance(passo.get("ateProximoEvento"),
                                           bool)):
                    erro_evento(onde + ": ateProximoEvento precisa ser "
                                "true/false, veio %s."
                                % _nome_tipo(passo.get("ateProximoEvento")),
                                estrutural=True)
                if passo.get("ateProximoEvento") and tipo not in (
                        "pasta", "vinheta", "comercial"):
                    erro_evento(onde + ": \"ate o proximo evento\" so vale "
                                 "para passo de pasta/vinheta/comercial.", estrutural=True)
                if tipo == "pasta":
                    pasta_bruta = passo.get("pasta")
                    pasta = _normalizar_pasta(pasta_bruta)
                    if isinstance(pasta_bruta, str) and (
                            len(pasta_bruta) > 1024
                            or len(pasta_bruta.split("/")) > 64
                            or any(len(parte) > 255 for parte in
                                   pasta_bruta.replace("\\", "/")
                                   .split("/"))):
                        erro_evento(
                            onde + ": pasta longa demais (%d "
                            "caracteres): %s - caminho assim nao "
                            "existe no disco/GitHub; use pasta do "
                            "projeto com nome curto."
                            % (len(pasta_bruta),
                               _curto(pasta_bruta, 160)))
                        continue
                    if _tem_surrogate(pasta_bruta):
                        erro_evento(
                            onde + ": pasta %s tem nome com bytes que "
                            "nao sao UTF-8 valido e nao entra na grade; "
                            "renomeie a pasta com letras comuns e "
                            "escolha de novo."
                            % _nome_seguro(pasta_bruta), estrutural=True)
                    elif pasta is None or not pasta:
                        erro_evento(
                            onde + ": pasta invalida %s (use uma pasta do "
                            "projeto, ex.: musicas/manha, vinhetas ou uma "
                            "pasta nova; a raiz \".\" nao e passo)."
                            % _repr_curto(pasta_bruta), estrutural=True)
                    elif pasta.split("/")[0].lower() in PASTAS_PROIBIDAS_PASSO:
                        erro_evento(
                            onde + ": pasta %s nao pode ser passo: %s. "
                            "Escolha uma pasta de audio (musicas/..., "
                            "vinhetas, comerciais ou pasta nova)."
                            % (pasta,
                               _motivo_pasta_proibida(
                                   pasta.split("/")[0].lower())))
                    elif repo_cache(pasta):
                        erro_evento(
                            onde + ": pasta %s esta em repo embutido "
                            "(%s/ com .git dentro) e nao entra na "
                            "grade; apague o .git de dentro de %s e "
                            "gere de novo."
                            % (pasta, repo_cache(pasta),
                               repo_cache(pasta)))
                    elif any(parte.lower() in PASTAS_PROIBIDAS_ANINHADAS
                             for parte in pasta.split("/")[1:]):
                        erro_evento(
                            onde + ": pasta %s e subpasta proibida "
                            "aninhada e nao entra na grade; escolha uma "
                            "pasta de audio do projeto." % pasta)
                    elif link_cache(resolver_cache(pasta)):
                        erro_evento(
                            onde + ": pasta %s e atalho/link (symlink/"
                            "junction) e nao entra na grade; copie a "
                            "pasta de verdade para dentro do projeto."
                            % pasta)
                    else:
                        # Uniao das variantes de caixa (v3.0.4):
                        # comerciais/ + Comerciais/ validam juntas,
                        # igual a grade mesclada que o motor toca.
                        destinos = variantes_cache(pasta)
                        if not destinos:
                            destino = _dentro_da_base(base, resolver_cache(pasta))
                            try:
                                destinos = [destino] if destino is not None \
                                    and destino.is_dir() else []
                            except OSError:
                                destinos = []
                        if not destinos:
                            erro_evento(onde + ": pasta nao existe: %s "
                                         "(crie a pasta e ponha MP3 "
                                         "nela)." % pasta)
                        else:
                            qtd_mp3, tem_valido = 0, False
                            invalidos, excluidos = [], []
                            for destino in destinos:
                                q, v, inv, exc = estado_pasta(destino)
                                qtd_mp3 += q
                                tem_valido = tem_valido or v
                                invalidos.extend(inv)
                                excluidos.extend(exc)
                            if excluidos:
                                avisos.append(
                                    onde + ": fora da grade na pasta %s "
                                    "(atalho/link, subpasta proibida ou nome invalido): "
                                    "%s" % (pasta,
                                            ", ".join(excluidos[:3])))
                            if qtd_mp3 == 0 and excluidos:
                                erro_evento(
                                    onde + ": pasta %s so tem MP3 fora "
                                    "da grade (atalho/link, subpasta "
                                    "proibida ou nome invalido: %s); o "
                                    "passo nunca "
                                    "tocaria. Copie o audio de verdade "
                                    "para dentro do projeto."
                                    % (pasta, ", ".join(excluidos[:3])))
                            elif qtd_mp3 == 0:
                                avisos.append(
                                    onde + ": pasta %s sem MP3 (nem nas "
                                    "subpastas); o passo sera PULADO ate "
                                    "colocar audio - nao toca outra "
                                    "pasta no lugar." % pasta)
                            elif not tem_valido:
                                erro_evento(
                                    onde + ": pasta %s so tem MP3 "
                                    "invalido(s) (%s); o passo nunca "
                                    "tocaria. Troque/converta o audio "
                                    "para MP3 valido."
                                    % (pasta, ", ".join(invalidos[:3])
                                       + ("..." if len(invalidos) > 3
                                          else "")))
                            elif invalidos:
                                avisos.append(
                                    onde + ": MP3 invalido(s) na pasta "
                                    "%s fora da grade: %s (o passo toca "
                                    "os validos)."
                                    % (pasta, ", ".join(invalidos[:3])))
                elif tipo == "arquivo":
                    arquivo_bruto = passo.get("arquivo")
                    arquivo = _normalizar_rel(arquivo_bruto)
                    if isinstance(arquivo_bruto, str) and (
                            len(arquivo_bruto) > 1024
                            or len(arquivo_bruto.split("/")) > 64
                            or any(len(parte) > 255 for parte in
                                   arquivo_bruto.replace("\\", "/")
                                   .split("/"))):
                        erro_evento(
                            onde + ": arquivo longo demais (%d "
                            "caracteres): %s - caminho assim nao "
                            "existe no disco/GitHub; use MP3 do "
                            "projeto com nome curto."
                            % (len(arquivo_bruto),
                               _curto(arquivo_bruto, 160)))
                        continue
                    if _tem_surrogate(arquivo_bruto):
                        erro_evento(
                            onde + ": arquivo %s tem nome com bytes que "
                            "nao sao UTF-8 valido e nao entra na grade; "
                            "renomeie o MP3 com letras comuns e escolha "
                            "de novo."
                            % _nome_seguro(arquivo_bruto), estrutural=True)
                    elif arquivo is None or not arquivo:
                        erro_evento(onde + ": arquivo invalido %s "
                                     "(caminho dentro da pasta da radio, "
                                     "ex.: comerciais/mercado.mp3)."
                                     % _repr_curto(arquivo_bruto),
                                    estrutural=True)
                    elif (arquivo.split("/")[0].lower()
                            in TOPOS_PROIBIDOS_ARQUIVO):
                        erro_evento(
                            onde + ": arquivo %s nao pode ser passo: %s. "
                            "Ponha o MP3 numa pasta de audio do projeto."
                            % (arquivo,
                               _motivo_pasta_proibida(
                                   arquivo.split("/")[0].lower())))
                    elif repo_cache(arquivo):
                        erro_evento(
                            onde + ": arquivo %s esta em repo embutido "
                            "(%s/ com .git dentro) e nao entra na "
                            "grade; apague o .git de dentro de %s e "
                            "gere de novo."
                            % (arquivo,
                               repo_cache(arquivo),
                               repo_cache(arquivo)))
                    elif any(parte.lower() in PASTAS_PROIBIDAS_ANINHADAS
                             for parte in arquivo.split("/")[:-1][1:]):
                        erro_evento(
                            onde + ": arquivo %s esta em subpasta "
                            "proibida aninhada e nao entra na grade; "
                            "ponha o MP3 numa pasta de audio do projeto."
                            % arquivo)
                    elif link_cache(real_cache(arquivo)):
                        erro_evento(
                            onde + ": arquivo %s e atalho/link "
                            "(symlink/junction) e nao entra na grade; "
                            "copie o MP3 de verdade para dentro do "
                            "projeto." % arquivo)
                    else:
                        destino = _dentro_da_base(
                            base, real_cache(arquivo))
                        if Path(arquivo).suffix.lower() != ".mp3":
                            erro_evento(onde + ": arquivo nao e MP3: %s"
                                         % arquivo)
                        elif destino is None or not _eh_arquivo(destino):
                            erro_evento(onde + ": arquivo nao existe: %s "
                                         "(confira o nome/pasta)."
                                         % arquivo)
                        else:
                            leitura = duracao_mp3(
                                destino, cancelar=cancelar,
                                progresso_arquivo=progresso_para(arquivo))
                            avisos_duracao(arquivo, leitura)
                            if not leitura["duracao"]:
                                erro_evento(
                                    onde + ": arquivo %s e MP3 invalido "
                                    "(sem frames validos); o passo nunca "
                                    "tocaria. Troque/converta o audio."
                                    % arquivo)
                            elif "/" not in arquivo:
                                # MP3 solto na raiz: toca na previa e
                                # esta na lista branca (v1.8) - avisa
                                # nomeando para nao faltar no envio
                                # (sem ele no GitHub, 404 e passo pulado).
                                avisos.append(
                                    onde + ": arquivo %s esta solto na "
                                    "RAIZ do projeto; ele faz parte da "
                                    "lista branca - envie esse MP3 da "
                                    "raiz junto ao GitHub, senao o passo "
                                    "e pulado no ar (404)." % arquivo)
                elif tipo in ("vinheta", "comercial"):
                    pasta_atalho = ("vinhetas" if tipo == "vinheta"
                                    else "comerciais")
                    variantes_atalho = variantes_cache(pasta_atalho)
                    destino = variantes_atalho[0] if variantes_atalho \
                        else base / pasta_atalho
                    if _eh_link(destino):
                        erro_evento(
                            onde + ": pasta %s/ e atalho/link (symlink/"
                            "junction) e nao entra na grade; copie a "
                            "pasta de verdade para dentro do projeto."
                            % pasta_atalho)
                    elif not variantes_atalho:
                        avisos.append(onde + ": pasta %s/ nao existe; o "
                                      "passo sera pulado." % pasta_atalho)
                    else:
                        qtd_mp3, tem_valido = 0, False
                        invalidos, excluidos = [], []
                        for destino in variantes_atalho:
                            q, v, inv, exc = estado_pasta(destino)
                            qtd_mp3 += q; tem_valido = tem_valido or v
                            invalidos.extend(inv); excluidos.extend(exc)
                        if excluidos:
                            avisos.append(
                                onde + ": fora da grade em %s/ "
                                "(atalho/link, subpasta proibida ou nome invalido): %s"
                                % (pasta_atalho,
                                   ", ".join(excluidos[:3])))
                        if qtd_mp3 == 0 and excluidos:
                            erro_evento(
                                onde + ": pasta %s/ so tem MP3 fora da "
                                "grade (atalho/link, subpasta proibida "
                                "ou nome invalido); o passo nunca "
                                "tocaria."
                                % pasta_atalho)
                        elif qtd_mp3 == 0:
                            avisos.append(onde + ": pasta %s/ sem MP3; o "
                                          "passo sera pulado ate colocar "
                                          "audio." % pasta_atalho)
                        elif not tem_valido:
                            erro_evento(
                                onde + ": pasta %s/ so tem MP3 invalido(s) "
                                "(%s); o passo nunca tocaria."
                                % (pasta_atalho,
                                   ", ".join(invalidos[:3])))
                elif tipo in ("sinal", "hora-certa"):
                    # Indice/cache (v3.1.5): 100 eventos x 200
                    # passos sinal resolviam candidatos com
                    # relative_to/iterdir por passo (15 s); agora
                    # o resultado por (tipo, minuto) e calculado
                    # uma vez e repetido O(1).
                    chave_sinal = (tipo, minutos)
                    if chave_sinal not in _cache_sinal:
                        pastas_hora = variantes_cache("hora-certa")
                        rels_hora = []
                        for p_hora in pastas_hora:
                            try:
                                rels_hora.append(
                                    p_hora.relative_to(base).as_posix())
                            except ValueError:
                                rels_hora.append("hora-certa")
                        if not rels_hora:
                            rels_hora = ["hora-certa"]
                        if tipo == "sinal":
                            nomes_cand = ("sinal.mp3", "sinal-hora.mp3",
                                          "sinal_hora.mp3", "Hora.mp3",
                                          "hora.mp3")
                            rotulo_arq = "hora-certa/sinal.mp3 (ou Hora.mp3)"
                        else:
                            hora_ev = (minutos // 60) \
                                if minutos is not None else 0
                            min_ev = (minutos % 60) \
                                if minutos is not None else 0
                            h12 = hora_ev % 12
                            if h12 == 0 and hora_ev == 12:
                                h12 = 12
                            nomes_cand = (
                                "%02d%02d.mp3" % (hora_ev, min_ev),
                                "%02d%02d.mp3" % (h12, min_ev),
                                "hora-%02d.mp3" % hora_ev)
                            rotulo_arq = (
                                "hora-certa/%02d%02d.mp3 (HHMM, "
                                "mapeamento 12h ou hora-%02d.mp3)"
                                % (hora_ev, min_ev, hora_ev))
                        existente_rel = None
                        for nome_cand in nomes_cand:
                            for rel_hora in rels_hora:
                                real = real_cache(
                                    rel_hora + "/" + nome_cand)
                                if _eh_arquivo(base / real):
                                    existente_rel = real
                                    break
                            if existente_rel:
                                break
                        if existente_rel is None:
                            _cache_sinal[chave_sinal] = (
                                rotulo_arq, "ausente", None)
                        elif link_cache(existente_rel):
                            _cache_sinal[chave_sinal] = (
                                rotulo_arq, "link", None)
                        else:
                            leitura = duracao_mp3(
                                base / existente_rel,
                                cancelar=cancelar,
                                progresso_arquivo=progresso_para(
                                    rotulo_arq))
                            _cache_sinal[chave_sinal] = (
                                rotulo_arq,
                                "ok" if leitura["duracao"]
                                else "invalido",
                                list(leitura["avisos"]))
                    rotulo_arq, estado_sinal, avisos_sinal = \
                        _cache_sinal[chave_sinal]
                    if avisos_sinal:
                        for aviso_s in avisos_sinal:
                            avisos.append(rotulo_arq + ": " + aviso_s)
                    if estado_sinal == "link":
                        erro_evento(
                            onde + ": %s e atalho/link (symlink/junction) "
                            "e nao entra na grade; copie o MP3 de "
                            "verdade para dentro do projeto." % rotulo_arq)
                    elif estado_sinal == "ausente":
                        avisos.append(onde + ": %s nao existe; o passo "
                                      "sera pulado ate colocar o audio."
                                      % rotulo_arq)
                    elif estado_sinal == "invalido":
                        erro_evento(
                            onde + ": %s e MP3 invalido; o passo "
                            "nunca tocaria. Troque/converta o audio."
                            % rotulo_arq)
            except OperacaoCancelada:
                raise
            except (OSError, RecursionError) as erro_passo:
                erro_evento(
                    onde + ": nao consegui conferir o passo "
                    "(%s); confira pasta/arquivo com nome "
                    "curto e legivel no projeto."
                    % _curto(str(erro_passo), 200))
        if evento.get("ativo") is False and len(erros) > inicio_erros:
            # Inativo: conteudo quebrado nao bloqueia os ativos
            # (aviso nomeando, preservado e relendo igual); estrutura
            # quebrada continua ERRO e recusa salvar - nunca grava
            # programacao.js que a ferramenta nao rele.
            quebrados = [(idx, erros[idx])
                         for idx in range(inicio_erros, len(erros))]
            del erros[inicio_erros:]
            for idx, problema in quebrados:
                if idx in estruturais:
                    erros.append(
                        "EVENTO INATIVO com erro de estrutura (nao "
                        "salva nem inativo, senao o arquivo nao "
                        "releria; corrija o campo): " + problema)
                else:
                    avisos.append(
                        "EVENTO INATIVO com problema (nao bloqueia "
                        "salvar os ativos; corrija antes de ativar): "
                        + problema)
        if evento.get("ativo", True) and minutos is not None and dias:
            ativos.append((minutos, set(dias), rotulo))
    if dias_cortados:
        avisos.append(_aviso_dias_cortados(
            dias_cortados, dias_maior,
            ("programacao.js", "evento(s)")))
    # Pares sem enumerar (v3.1.2): total exato por agrupamento,
    # exemplos com teto numa linha agregada por tipo.
    (total_mesmo, exemplos_mesmo,
     total_perto, exemplos_perto) = _pares_eventos(ativos)
    if total_mesmo == 1:
        a, b = exemplos_mesmo[0]
        erros.append("%s e %s: dois eventos ativos no mesmo "
                     "horario e dia. Mude um horario ou os dias."
                     % (ativos[a][2], ativos[b][2]))
    elif total_mesmo > 1:
        erros.append(
            "%d pares de eventos ativos no mesmo horario e dia "
            "(ex.: %s%s). Mude um horario ou os dias de cada par; "
            "corrija os mostrados e valide de novo."
            % (total_mesmo,
               "; ".join("%s e %s" % (ativos[a][2], ativos[b][2])
                         for a, b in exemplos_mesmo),
               ("; e mais %d par(es) omitido(s) neste aviso"
                % (total_mesmo - len(exemplos_mesmo)))
               if total_mesmo > len(exemplos_mesmo) else ""))
    if total_perto == 1:
        a, b = exemplos_perto[0]
        avisos.append("%s e %s: eventos a menos de 5 minutos um "
                      "do outro (inclusive atravessando a "
                      "meia-noite); a sequencia do primeiro pode "
                      "ser cortada." % (ativos[a][2], ativos[b][2]))
    elif total_perto > 1:
        avisos.append(
            "%d pares de eventos a menos de 5 minutos um do "
            "outro (inclusive atravessando a meia-noite; ex.: "
            "%s%s); a sequencia do primeiro pode ser cortada."
            % (total_perto,
               "; ".join("%s e %s" % (ativos[a][2], ativos[b][2])
                         for a, b in exemplos_perto),
               ("; e mais %d par(es) omitido(s) neste aviso"
                % (total_perto - len(exemplos_perto)))
               if total_perto > len(exemplos_perto) else ""))
    if passos_omitidos_teto[0]:
        avisos.append(
            "Validacao cortada pelo teto total de passos: "
            "conferidos os primeiros %d passo(s), %d passo(s) "
            "omitido(s) pelo teto de %d no total (acima do "
            "teto ja e erro e nada salva; enxugue e valide "
            "de novo para conferir o resto)."
            % (total_passos, passos_omitidos_teto[0],
               PASSOS_TOTAL_MAX))
    # Avisos repetidos (mesmo arquivo em muitos passos) uma vez so.
    avisos_unicos = list(dict.fromkeys(avisos))
    # Linhas agregadas (dias cortados, pares) primeiro: o teto
    # nao pode esconder justamente o resumo do problema (v3.1.2).
    _tempo_validacao = time.monotonic() - _inicio_validacao
    if _tempo_validacao > 2.0:
        avisos.append(
            "Validacao de %d evento(s)/%d passo(s) levou %.1fs "
            "(tetos: %d eventos, %d passos/evento, %d passos "
            "no total); enxugue a programacao se a janela "
            "demorar."
            % (total_eventos_bruto, total_passos_bruto,
               _tempo_validacao, EVENTOS_MAX,
               PASSOS_EVENTO_MAX, PASSOS_TOTAL_MAX))
    def _prioritario(texto):
        return ("dias com mais de 7 itens" in texto
                or "pares de eventos" in texto
                or "dois eventos ativos no mesmo" in texto
                or "eventos a menos de 5 minutos" in texto
                or "acima do teto" in texto
                or "cortada pelo teto" in texto
                or "Validacao de" in texto)
    erros = ([e for e in erros if _prioritario(e)]
             + [e for e in erros if not _prioritario(e)])
    avisos_unicos = ([a for a in avisos_unicos if _prioritario(a)]
                     + [a for a in avisos_unicos
                        if not _prioritario(a)])
    # Log com teto (v3.1.5): nome/pasta/arquivo gigante
    # truncado com total de caracteres, GUI/CLI/workflow.
    erros = [_curto(e, 600) for e in erros]
    avisos_unicos = [_curto(a, 600) for a in avisos_unicos]
    return (_agregar_com_teto(erros, "erro(s)"),
            _agregar_com_teto(avisos_unicos, "aviso(s)"))


def _programacao_limpa(programacao, base=None):
    """Copia normalizada para gravar (ordenada, so campos conhecidos).

    Caminhos normalizam ("musicas//manha", "./musicas/./manha/" ->
    "musicas/manha"; arquivo idem, sem mutilar ".oculto.mp3") e, com
    base, ganham a caixa real do disco. Horario "7:05" -> "07:05".
    """
    eventos = []
    bruto = (programacao.get("eventos")
             if isinstance(programacao, dict) else None)
    for evento in bruto if isinstance(bruto, list) else []:
        if not isinstance(evento, dict):
            continue
        passos = []
        passos_brutos = evento.get("passos")
        for passo in passos_brutos if isinstance(passos_brutos, list) else []:
            if not isinstance(passo, dict):
                continue
            limpo = {"tipo": passo.get("tipo")}
            if passo.get("tipo") == "pasta":
                pasta = _normalizar_pasta(passo.get("pasta"))
                if pasta is None:
                    # Evento inativo quebrado: preserva como veio
                    # (o aviso nomeia; nada e mutilado em silencio).
                    pasta = passo.get("pasta") \
                        if isinstance(passo.get("pasta"), str) else ""
                elif base is not None and pasta:
                    pasta = _resolver_pasta(base, pasta)
                limpo["pasta"] = pasta
            if passo.get("tipo") == "arquivo":
                arquivo = _normalizar_rel(passo.get("arquivo"))
                if arquivo is None:
                    arquivo = passo.get("arquivo") \
                        if isinstance(passo.get("arquivo"), str) else ""
                elif base is not None and arquivo:
                    arquivo = _caminho_real_rel(base, arquivo)
                limpo["arquivo"] = arquivo
            if passo.get("ateProximoEvento"):
                limpo["ateProximoEvento"] = True
            else:
                qtd_bruta = passo.get("quantidade", 1)
                limpo["quantidade"] = (
                    int(qtd_bruta)
                    if _numero_programacao_valido(
                        qtd_bruta, 1, 999, inteiro=True) else 1)
            passos.append(limpo)
        horario = evento.get("horario")
        m = (re.match(r"^([0-9]{1,2}):([0-9]{2})$", horario.strip())
             if isinstance(horario, str) else None)
        nome = evento.get("nome")
        dias = evento.get("dias")
        janela_bruta = evento.get("janelaSegundos", 180)
        if _numero_programacao_valido(
                janela_bruta, 0, 86400, inteiro=True):
            janela = int(janela_bruta)
        else:
            # Fracao/negativo/gigante: validar nomeia antes
            # de gravar; aqui vale o padrao do motor (180),
            # nunca a fracao que o motor descartaria.
            janela = 180
        eventos.append({
            # Horario invalido (evento inativo quebrado) preserva
            # como veio, com aviso nomeando - nunca vira 00:00 mudo.
            "horario": ("%02d:%02d" % (int(m.group(1)), int(m.group(2)))
                        if m and int(m.group(1)) <= 23
                        and int(m.group(2)) <= 59
                        else horario.strip()
                        if isinstance(horario, str) else "00:00"),
            "nome": nome.strip() if isinstance(nome, str) else "",
            "dias": _dias_limpa(dias),
            "ativo": bool(evento.get("ativo", True)),
            "inicioModo": evento.get("inicioModo", "cortar"),
            "janelaSegundos": janela,
            "passos": passos})
    eventos.sort(key=lambda e: (e["horario"], e["nome"].lower()))
    return {"eventos": eventos}


def salvar_programacao(base, programacao, progresso=None, cancelar=None):
    """Valida e GRAVA programacao.js (backup datado, troca atomica).

    Invalida: levanta ProgramacaoInvalidaError nomeando evento/passo e
    NAO toca no arquivo anterior. Evento inativo com conteudo
    quebrado salva com AVISO nomeando (nao bloqueia os ativos);
    estrutura quebrada recusa mesmo inativo (arquivo sempre rele). Cancelar antes da troca
    nao grava nada. Devolve (backup_ou_None, avisos).
    """
    base = Path(base)
    erros, avisos = validar_programacao(
        programacao, base, progresso=progresso, cancelar=cancelar)
    if erros:
        raise ProgramacaoInvalidaError(erros)
    if cancelar is not None and cancelar():
        raise OperacaoCancelada(
            "Salvar cancelado pelo usuario; programacao.js anterior "
            "NAO foi alterada.")
    limpa = _programacao_limpa(programacao, base=base)
    destino = base / "programacao.js"
    conteudo = (
        "/* programacao.js - Eventos programados da Radio GitHub Automatica.\n"
        " * Editado pelo Montar_Programacao.pyw " + VERSAO
        + " (aba Programacao); salvar\n"
        " * na ferramenta regrava este arquivo com backup em backups/.\n"
        " * Sem eventos, vale so a grade automatica (blocos do config.js).\n"
        " * Regras de sequencia/colisao/preenchimento no MANUAL.txt. */\n"
        "window.RADIO_PROGRAMACAO = "
        + json.dumps(limpa, ensure_ascii=False, indent=1) + ";\n"
        "if (typeof module !== \"undefined\" && module.exports) "
        "module.exports = window.RADIO_PROGRAMACAO;\n")
    try:
        conteudo.encode("utf-8")
    except UnicodeEncodeError:
        # Defesa em profundidade (v3.1.1): validar ja nomeia
        # nome/pasta/arquivo com surrogate; se escapar, recusa
        # ANTES de backup/gravar, sem traceback.
        raise ProgramacaoInvalidaError([
            "programacao com caractere invalido (surrogate "
            "solto em nome/pasta/arquivo, nao grava em UTF-8); "
            "corrija com letras comuns. Nada foi gravado."])
    backup = None
    if destino.is_file():
        backup = _backup_datado(base, destino, "programacao")
    if cancelar is not None and cancelar():
        raise OperacaoCancelada(
            "Salvar cancelado pelo usuario; programacao.js anterior "
            "NAO foi alterada.")
    _gravar_atomico(destino, conteudo)
    return backup, avisos


def descricao_passo(passo):
    if not isinstance(passo, dict):
        return "Passo invalido (%s)" % _nome_tipo(passo)
    tipo = passo.get("tipo")
    if tipo == "sinal":
        base_txt = "Sinal de hora"
    elif tipo == "hora-certa":
        base_txt = "Hora certa (minuto exato do evento)"
    elif tipo == "vinheta":
        base_txt = "Vinheta (rotacao vinhetas/padrao)"
    elif tipo == "comercial":
        base_txt = "Comercial (pasta comerciais)"
    elif tipo == "arquivo":
        base_txt = "Arquivo: " + _curto(
            _normalizar_rel(passo.get("arquivo"))
            or str(passo.get("arquivo") or "?"), 200)
    else:
        base_txt = "Pasta: " + _curto(
            _normalizar_pasta(passo.get("pasta"))
            or str(passo.get("pasta") or "?"), 200)
    if passo.get("ateProximoEvento"):
        return base_txt + " - ate o proximo evento"
    qtd = passo.get("quantidade", 1)
    if not _numero_programacao_valido(qtd, 1, 999, inteiro=True):
        return base_txt + " x? (quantidade invalida)"
    return base_txt + (" x%d" % qtd if qtd != 1 else "")


def _duracao_passo_estimada(passo, grade, horario_evento):
    """Segundos estimados do passo (None = preenche/desconhecido)."""
    if not isinstance(grade, dict) or not isinstance(passo, dict):
        return None
    if passo.get("ateProximoEvento"):
        return None
    qtd = passo.get("quantidade", 1)
    if not _numero_programacao_valido(qtd, 1, 999, inteiro=True):
        qtd = 1
    arquivos = grade.get("arquivos")
    if not isinstance(arquivos, dict):
        arquivos = {}
    if passo.get("tipo") == "arquivo":
        arquivo = _normalizar_rel(passo.get("arquivo")) or ""
        item = arquivos.get(arquivo)
        if item is None:  # caixa diferente da grade
            item = next((v for k, v in arquivos.items()
                         if isinstance(k, str)
                         and k.lower() == arquivo.lower()), None)
        return (item["duracao"] * qtd
                if isinstance(item, dict)
                and isinstance(item.get("duracao"), (int, float))
                else None)
    hora_certa = grade.get("horaCerta")
    if not isinstance(hora_certa, dict):
        hora_certa = {}
    if passo.get("tipo") == "sinal":
        item = hora_certa.get("sinal")
        return (item["duracao"] * qtd
                if isinstance(item, dict)
                and isinstance(item.get("duracao"), (int, float))
                else None)
    if passo.get("tipo") == "hora-certa":
        # "7:05" vale: hora e o numero antes dos dois-pontos.
        m = (re.match(r"^([0-9]{1,2}):([0-9]{2})$", horario_evento.strip())
             if isinstance(horario_evento, str) else None)
        hora = int(m.group(1)) % 24 if m else 0
        minuto = int(m.group(2)) if m else 0
        minutos = hora_certa.get("minutos")
        item = None
        if isinstance(minutos, dict):
            h12 = hora % 12
            if h12 == 0 and hora == 12:
                h12 = 12
            item = (minutos.get("%02d%02d" % (hora, minuto))
                    or minutos.get("%02d%02d" % (h12, minuto)))
        if item is None:
            horas = hora_certa.get("horas")
            item = (horas.get("%02d" % hora)
                    if isinstance(horas, dict) else None)
        return (item["duracao"] * qtd
                if isinstance(item, dict)
                and isinstance(item.get("duracao"), (int, float))
                else None)
    if passo.get("tipo") == "vinheta":
        pool = grade.get("vinhetas")  # rotacao padrao, nao pool total
    else:
        pasta = {"comercial": "comerciais"}.get(
            passo.get("tipo"), _normalizar_pasta(passo.get("pasta")) or "")
        pastas = grade.get("pastas")
        pool = pastas.get(pasta) if isinstance(pastas, dict) else None
    if not isinstance(pool, list) or not pool:
        return None
    duracoes = [i["duracao"] for i in pool
                if isinstance(i, dict)
                and isinstance(i.get("duracao"), (int, float))]
    if not duracoes:
        return None
    return sum(duracoes) / len(duracoes) * qtd


def _horario_texto(evento):
    horario = evento.get("horario") if isinstance(evento, dict) else None
    if isinstance(horario, str):
        m = re.match(r"^([0-9]{1,2}):([0-9]{2})$", horario.strip())
        if m:
            return "%02d:%02d" % (int(m.group(1)), int(m.group(2)))
    return "??:??"


def _tipo_pasta_resumo(pasta):
    p = (pasta or "").strip().replace("\\", "/").lower() \
        if isinstance(pasta, str) else ""
    if p == "vinhetas" or p.startswith("vinhetas/"):
        return "vinheta"
    if p == "comerciais" or p.startswith("comerciais/"):
        return "comercial"
    return "musica"


def _tipo_arquivo_resumo(arquivo):
    a = (arquivo or "").strip().replace("\\", "/").lower() \
        if isinstance(arquivo, str) else ""
    if a.startswith("vinhetas/"):
        return "vinheta"
    if a.startswith("comerciais/"):
        return "comercial"
    if a.startswith("hora-certa/"):
        return "hora-certa"
    return "musica"


def texto_programacao(programacao, grade=None):
    """Linha do dia montada: eventos, sequencia e preenchimento.

    Defensivo contra programacao plantada (null/tipo errado): nomeia
    o item invalido em vez de quebrar o resumo. Teto agregado
    ja no inicio (v3.1.3): 1.000 eventos nao geram 211k de log
    na GUI/CLI/Resumo - primeiros eventos/passos + total e
    omitidos, sem montar o texto gigante antes de cortar.
    """
    linhas = ["PROGRAMACAO POR EVENTOS (programacao.js)", "-" * 56]
    bruto = (programacao.get("eventos")
             if isinstance(programacao, dict) else None)
    bruto = bruto if isinstance(bruto, list) else []
    total_passos_bruto = sum(
        len(e.get("passos")) for e in bruto
        if isinstance(e, dict) and isinstance(e.get("passos"), list))
    if not bruto:
        linhas.append("Sem eventos: vale so a grade automatica "
                      "(blocos do config.js + vinheta/comercial/hora).")
        return "\n".join(linhas)
    if len(bruto) > EVENTOS_TEXTO_MAX or \
            total_passos_bruto > EVENTOS_TEXTO_MAX * PASSOS_TEXTO_MAX:
        linhas.append(
            "Linha do dia com teto: %d evento(s) e %d passo(s) "
            "no total; mostrados os primeiros %d evento(s) por "
            "horario e ate %d passo(s) por evento (omitidos %d "
            "evento(s) neste texto; a validacao confere todos "
            "ate o teto de %d eventos)."
            % (len(bruto), total_passos_bruto, EVENTOS_TEXTO_MAX,
               PASSOS_TEXTO_MAX,
               max(0, len(bruto) - EVENTOS_TEXTO_MAX),
               EVENTOS_MAX))
    eventos = sorted(bruto, key=_horario_texto)
    total_eventos = len(eventos)
    eventos = eventos[:EVENTOS_TEXTO_MAX]
    dias_cortados = 0
    dias_maior = 0
    if isinstance(programacao, dict):
        try:
            dias_cortados = int(programacao.get("_dias_cortados")
                                or 0)
            dias_maior = int(programacao.get("_dias_maior_lista")
                             or 0)
        except (TypeError, ValueError):
            dias_cortados = dias_maior = 0
    for i, evento in enumerate(eventos):
        if not isinstance(evento, dict):
            linhas.append("Evento %d invalido (%s) - ignorado; "
                          "corrija o programacao.js."
                          % (i + 1, _nome_tipo(evento)))
            continue
        dias_brutos = evento.get("dias")
        dias, cortado = _dias_unicos_validos(dias_brutos)
        if cortado:
            dias_cortados += 1
            dias_maior = max(dias_maior, len(dias_brutos))
        if dias == [0, 1, 2, 3, 4, 5, 6]:
            dias_txt = "todos os dias"
        elif dias == [1, 2, 3, 4, 5]:
            dias_txt = "seg a sex"
        elif dias == [0, 6]:
            dias_txt = "fim de semana"
        else:
            dias_txt = "/".join(DIAS_NOMES[d] for d in dias) or "sem dias"
        estado = "" if evento.get("ativo", True) else " [INATIVO]"
        modo = ("aguardar fim (janela %ss)" % evento.get("janelaSegundos", 180)
                if evento.get("inicioModo") == "aguardar"
                else "cortar ja no horario")
        nome = evento.get("nome")
        linhas.append("%s  %s (%s; %s)%s" % (
            _horario_texto(evento),
            _curto(nome, 120)
            if isinstance(nome, str) and nome else "(sem nome)",
            dias_txt, modo, estado))
        total = 0.0
        conhecido = True
        musicas_explicitas = 0
        passos = evento.get("passos")
        passos = passos if isinstance(passos, list) else []
        for j, passo in enumerate(passos[:PASSOS_TEXTO_MAX]):
            dur = _duracao_passo_estimada(passo, grade, evento.get("horario"))
            if dur is None:
                conhecido = False
                dur_txt = ""
            else:
                total += dur
                dur_txt = "  (~%d:%02d)" % (dur // 60, dur % 60)
            silencio_txt = ""
            if (isinstance(grade, dict)
                    and isinstance(passo, dict)
                    and passo.get("tipo") in ("sinal",
                                              "hora-certa")
                    and not passo.get("ateProximoEvento")
                    and dur is None):
                # Passo sem arquivo nao toca e nao suprime a
                # marca automatica do mesmo tipo (v3.2.2):
                # silencio nomeado, nao passo mudo no texto.
                silencio_txt = (
                    "  ! SEM ARQUIVO na grade: este passo "
                    "NAO toca (silencio aqui) e nao suprime "
                    "a marca automatica de %s"
                    % ("sinal" if passo.get("tipo") == "sinal"
                       else "hora certa"))
            linhas.append("   %d. %s%s%s" % (
                j + 1, _curto(descricao_passo(passo), 200),
                dur_txt, silencio_txt))
            if isinstance(passo, dict) and not passo.get("ateProximoEvento"):
                qtd_passo = passo.get("quantidade", 1)
                if _numero_programacao_valido(
                        qtd_passo, 1, 999, inteiro=True):
                    qtd_passo = int(qtd_passo)
                    if passo.get("tipo") == "pasta" and \
                            _tipo_pasta_resumo(passo.get("pasta")) == "musica":
                        musicas_explicitas += int(qtd_passo)
                    elif passo.get("tipo") == "arquivo" and \
                            _tipo_arquivo_resumo(passo.get("arquivo")) == "musica":
                        musicas_explicitas += int(qtd_passo)
        for passo in passos[PASSOS_TEXTO_MAX:]:
            if isinstance(passo, dict) \
                    and not passo.get("ateProximoEvento"):
                qtd_passo = passo.get("quantidade", 1)
                if _numero_programacao_valido(
                        qtd_passo, 1, 999, inteiro=True) and (
                        (passo.get("tipo") == "pasta" and
                         _tipo_pasta_resumo(passo.get("pasta"))
                         == "musica")
                        or (passo.get("tipo") == "arquivo" and
                            _tipo_arquivo_resumo(
                                passo.get("arquivo")) == "musica")):
                    musicas_explicitas += int(qtd_passo)
        if len(passos) > PASSOS_TEXTO_MAX:
            linhas.append(
                "   ... e mais %d passo(s) omitido(s) neste "
                "texto (total %d passo(s) neste evento)."
                % (len(passos) - PASSOS_TEXTO_MAX, len(passos)))
        if musicas_explicitas >= 10:
            linhas.append(
                "   ! sequencia explicita com %d musicas: a cadencia "
                "automatica (vinheta/insercoes) conta so musica "
                "automatica/preenchimento e congela na sequencia - "
                "sem rajada depois, mas a taxa do dia cai. Para "
                "manter a cadencia dentro do bloco, intercale passo "
                "vinheta ou pasta da insercao." % musicas_explicitas)
        proximo = (_horario_texto(eventos[i + 1])
                   if i + 1 < len(eventos)
                   else "24:00" if total_eventos <= len(eventos)
                   else "o proximo evento omitido")
        tem_ate = any(isinstance(p, dict) and p.get("ateProximoEvento")
                      for p in passos)
        if tem_ate:
            linhas.append("   -> preenche ate %s com a pasta do ultimo "
                          "passo + regras automaticas" % proximo)
        else:
            linhas.append("   -> sequencia ~%s; depois preenche ate %s "
                          "com a ultima pasta de musica (ou bloco) + "
                          "regras automaticas, sem buraco"
                          % (("%d:%02d" % (total // 60, total % 60))
                             if conhecido else "?", proximo))
    if dias_cortados:
        linhas.append("   ! " + _aviso_dias_cortados(
            dias_cortados, dias_maior,
            ("programacao.js", "evento(s)")))
    return _nome_seguro("\n".join(linhas))


# ---------------------------------------------------------------- previa local
# Lista branca da previa: SO o que o app publicavel usa. Fora:
# backups/, .git/, a ferramenta, MANUAL/PASSO/LEIA-ME (.txt), qualquer
# outro arquivo, listagem de diretorio, atalho/link para fora e
# traversal (..). LEIA-ME-*.mp3 e audio da grade e e servido.
ARQUIVOS_APP_PREVIA = {"index.html", "style.css", "app.js", "motor.js",
                       "config.js", "grade.js", "programacao.js",
                       "manifest.webmanifest", "sw.js", ".nojekyll",
                       "favicon.ico"}
EXT_PREVIA_IMAGEM = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg",
                     ".ico"}


def _previa_permitido(rel):
    """rel (posix, normalizado) pode ser servido na previa local?"""
    if _tem_surrogate(str(rel)):
        return False  # nome invalido: fora da grade e da previa
    partes = [p for p in str(rel).split("/") if p]
    if not partes or any(p in ("..", ".") for p in partes):
        return False
    if any(p.lower() in PASTAS_PROIBIDAS_ANINHADAS
           for p in partes[:-1]):
        return False
    topo = partes[0].lower()
    if topo in ("backups", ".git"):
        return False
    nome = partes[-1]
    ext = Path(nome).suffix.lower()
    if len(partes) == 1:
        return (nome in ARQUIVOS_APP_PREVIA or ext == ".mp3"
                or ext in EXT_PREVIA_IMAGEM)
    if topo in ("icons", "logo", "slides"):
        return ext in EXT_PREVIA_IMAGEM
    if ext == ".mp3":
        return True  # pastas de audio, inclusive pasta nova
    if ext in EXT_PREVIA_IMAGEM:
        return True  # logo/slide em pasta propria (config)
    return False


def criar_servidor_previa(base, porta=8765):
    """Previa so em 127.0.0.1, lista branca, com defesa de Host.

    Host diferente de 127.0.0.1/localhost na porta certa e recusado
    (DNS rebinding: pagina maliciosa apontando um dominio para
    127.0.0.1 nao le a previa). So GET/HEAD; "/" serve index.html;
    diretorio nao lista; link/traversal recusados. Range de audio
    (seek no navegador) e atendido.
    """
    import mimetypes
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    from urllib.parse import unquote, urlsplit

    base = Path(base).resolve()

    class Previa(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _host_valido(self):
            host = (self.headers.get("Host") or "").strip().lower()
            porta_real = self.server.server_address[1]
            return host in ("127.0.0.1:%d" % porta_real,
                            "localhost:%d" % porta_real,
                            "[::1]:%d" % porta_real)

        def _recusar(self, codigo, texto):
            corpo = texto.encode("utf-8")
            self.send_response(codigo)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            if self.command != "HEAD":
                try:
                    self.wfile.write(corpo)
                except (BrokenPipeError, ConnectionResetError):
                    pass

        def _servir(self):
            if not self._host_valido():
                return self._recusar(
                    403, "Previa local: Host recusado (use "
                         "127.0.0.1 na porta da previa).")
            caminho_url = unquote(urlsplit(self.path).path)
            if "\x00" in caminho_url or "\\" in caminho_url:
                return self._recusar(403, "Caminho recusado.")
            if caminho_url in ("", "/"):
                rel = "index.html"
            else:
                rel = caminho_url.lstrip("/")
            partes = [p for p in rel.split("/") if p]
            if any(p in ("..", ".") for p in partes) \
                    or not _previa_permitido(rel):
                return self._recusar(
                    403, "Fora da lista branca da previa local "
                         "(so arquivos publicaveis do app/audio/"
                         "logo/slides/icons).")
            rel = "/".join(partes)
            if _repo_embutido_de(base, rel):
                return self._recusar(
                    403, "Repo embutido nao e servido na previa "
                         "(fora da grade).")
            destino = base.joinpath(*partes)
            atual = base
            for parte in partes:
                atual = atual / parte
                if _eh_link(atual):
                    return self._recusar(
                        403, "Atalho/link nao e servido na previa.")
            if not destino.is_file():
                return self._recusar(404, "Nao encontrado na previa.")
            try:
                destino.resolve().relative_to(base)
            except ValueError:
                return self._recusar(403, "Caminho fora da pasta.")
            tamanho = destino.stat().st_size
            tipo = {".webmanifest": "application/manifest+json",
                    ".js": "text/javascript; charset=utf-8",
                    ".css": "text/css; charset=utf-8",
                    ".html": "text/html; charset=utf-8",
                    ".mp3": "audio/mpeg"}.get(
                        destino.suffix.lower(),
                        mimetypes.guess_type(destino.name)[0]
                        or "application/octet-stream")
            inicio, fim, parcial = 0, tamanho - 1, False
            faixa = self.headers.get("Range") or ""
            m = re.match(r"^bytes=([0-9]*)-([0-9]*)$", faixa.strip())
            if m and tamanho:
                if m.group(1) == "" and m.group(2) == "":
                    return self._recusar(416, "Faixa invalida.")
                if m.group(1) == "":
                    inicio = max(0, tamanho - int(m.group(2)))
                else:
                    inicio = int(m.group(1))
                    if m.group(2):
                        fim = min(tamanho - 1, int(m.group(2)))
                if inicio > fim or inicio >= tamanho:
                    return self._recusar(416, "Faixa fora do arquivo.")
                parcial = True
            self.send_response(206 if parcial else 200)
            self.send_header("Content-Type", tipo)
            self.send_header("Content-Length",
                             str(max(0, fim - inicio + 1)))
            self.send_header("Accept-Ranges", "bytes")
            self.send_header("Cache-Control", "no-store")
            if parcial:
                self.send_header("Content-Range",
                                 "bytes %d-%d/%d" % (inicio, fim, tamanho))
            self.end_headers()
            if self.command == "HEAD":
                return
            restante = fim - inicio + 1
            try:
                with open(destino, "rb") as arquivo:
                    arquivo.seek(inicio)
                    while restante > 0:
                        bloco = arquivo.read(min(65536, restante))
                        if not bloco:
                            break
                        self.wfile.write(bloco)
                        restante -= len(bloco)
            except (BrokenPipeError, ConnectionResetError):
                pass  # navegador fechou/trocou de faixa: normal

        do_GET = _servir
        do_HEAD = _servir

        def _metodo_recusado(self):
            self._recusar(405, "Previa local: so leitura (GET/HEAD).")

        do_POST = _metodo_recusado
        do_PUT = _metodo_recusado
        do_DELETE = _metodo_recusado

    try:
        return ThreadingHTTPServer(("127.0.0.1", porta), Previa)
    except OSError:
        return ThreadingHTTPServer(("127.0.0.1", 0), Previa)


def _executar_grade_resumo(base, gerar, progresso=None,
                           cancelar=None):
    """Resumo/Gerar da GUI igual a CLI (v3.1.3), sem Tk.

    Valida a programacao salva com validar_programacao (pares
    agregados com total, tetos) ANTES de gerar: programacao
    invalida -> Gerar RECUSA nomeando, sem gravar grade
    quebrada nem tocar na anterior, e o status nao diz
    "Pronto"; Resumo mostra a invalidade agregada no log com
    teto. Devolve {"texto", "status", "invalida", "gerou"}.
    OperacaoCancelada propaga (quem chama nomeia o cancelado).
    """
    base = Path(base)
    prog, erro_prog, _existe = carregar_programacao(base)
    if erro_prog:
        erros, avisos = [erro_prog], []
    else:
        erros, avisos = validar_programacao(
            prog, base, progresso=progresso, cancelar=cancelar)
    secao_validacao = ""
    if avisos:
        secao_validacao += "\n" + "\n".join(
            "AVISO: " + _curto(a, 600) for a in avisos)
    if erros:
        secao_validacao += (
            "\n\nPROGRAMACAO INVALIDA:\n"
            + "\n".join("  - " + _curto(e, 600) for e in erros))
    if gerar and erros:
        texto = (
            "GERACAO RECUSADA: programacao invalida (ver "
            "abaixo); grade.js anterior nao foi alterada e "
            "nada foi gravado." + secao_validacao
            + "\n\nCorrija os eventos na aba Programacao, "
              "salve e gere de novo.")
        return {"texto": _nome_seguro(texto),
                "status": "Programacao invalida - geracao "
                          "recusada (ver registro).",
                "invalida": True, "gerou": False}
    try:
        if gerar:
            grade, resumo, backup = gerar_grade(
                base, progresso=progresso, cancelar=cancelar)
            texto = texto_resumo(resumo, prog, grade)
            texto += ("\n\ngrade.js SEM MUDANCA (ja estava "
                      "atual; nada gravado)."
                      if resumo.get("grade_sem_mudanca")
                      else "\n\ngrade.js GERADO.")
            if backup:
                texto += "\nBackup do anterior: backups/" \
                    + backup.name
        else:
            grade, resumo = varrer(base, progresso=progresso,
                                   cancelar=cancelar)
            texto = texto_resumo(resumo, prog, grade)
            texto += "\n\n(Resumo: nada foi gravado.)"
    except GradeVaziaError as erro:
        texto = ""
        if erro.resumo is not None:
            texto = texto_resumo(erro.resumo) + "\n\n"
        texto += "GERACAO RECUSADA: " + str(erro) \
            + secao_validacao
        return {"texto": _nome_seguro(texto),
                "status": "Geracao recusada: grade vazia "
                          "(nada gravado).",
                "invalida": bool(erros), "gerou": False}
    texto += secao_validacao
    if erros:
        status = "Programacao invalida (ver registro)."
    elif not resumo["total_musicas"]:
        # Grade vazia nao e "Pronto" (v3.1.5, igual CLI rc=2).
        status = "Grade vazia: nenhuma musica valida (ver registro)."
    else:
        status = "Pronto."
    return {"texto": _nome_seguro(texto), "status": status,
            "invalida": bool(erros), "gerou": bool(gerar)}


# ------------------------------------------------------------------------- GUI
# ---------------------------------------------------------------------
# Editor do config.js (v3.2.0): Jose edita tudo quando quiser.
# Editar NAO grava sozinho; salvar_config_editor grava com
# backup datado, sincroniza manifest (name/short_name/tema) e
# index (<title>/theme-color) e copia a logo escolhida para
# logo/logo.png com backup. Campos desconhecidos dele sao
# preservados no round-trip (o estado parte do config lido e
# so os campos conhecidos mudam); comentarios NAO sao
# preservados - declarado no cabecalho gravado e o original
# fica no backup.
def config_padrao_v320():
    """Padroes do esquema config.js v3.2.0."""
    return {
        "nome": "Sua Radio",
        "slogan": "",
        "mostrarNomeSlogan": False,
        "cores": {
            "fundo": "#0b1220", "fundoCartao": "#131e33",
            "texto": "#f5f7fa", "textoSuave": "#c3cede",
            "destaque": "#ffb703", "destaqueTexto": "#1a1200",
            "borda": "#2c3d5c",
        },
        "fusoRadio": FUSO_RADIO_PADRAO,
        "autoplay": False,
        "volumePadrao": 0.9,
        "slidesSegundos": 8,
        "redes": {"whatsapp": "", "youtube": "",
                  "instagram": "", "facebook": "", "site": ""},
        "vinhetaACada": 3,
        "vinhetaPasta": "",
        "comerciais": True,
        "comerciaisMinutos": [15, 30, 45],
        "comerciaisPorIntervalo": 2,
        "comerciaisModo": "aguardar",
        "janelaComercialSegundos": 300,
        "sinal": True,
        "sinalMinutos": [0],
        "sinalQuantidade": 1,
        "sinalModo": "aguardar",
        "sinalJanelaSegundos": 180,
        "horaCerta": True,
        "horaCertaMinutos": [0],
        "horaCertaQuantidade": 1,
        "horaCertaModo": "aguardar",
        "horaCertaJanelaSegundos": 180,
        "sinalHoraOrdem": "sinal-hora",
        "supressaoSinalHoraMinutos": 10,
        "espacamentoInsercaoVinhetaMusicas": 1,
        "repeticaoMinimaMusicaMinutos": 0,
        "repeticaoMinimaArtistaMinutos": 0,
        "pastasNovasNaRotacao": False,
        "insercoesAutomaticas": [
            {"pasta": "chamadas", "aCadaMusicas": 8},
            {"pasta": "vinhetas/educativos",
             "aCadaMusicas": 12},
        ],
        "blocos": [
            {"nome": "Madrugada", "inicio": "00:00",
             "fim": "05:00", "dias": [0, 1, 2, 3, 4, 5, 6],
             "pasta": "madrugada"},
            {"nome": "Manha", "inicio": "05:00", "fim": "12:00",
             "dias": [0, 1, 2, 3, 4, 5, 6], "pasta": "manha"},
            {"nome": "Tarde", "inicio": "12:00", "fim": "18:00",
             "dias": [0, 1, 2, 3, 4, 5, 6], "pasta": "tarde"},
            {"nome": "Noite", "inicio": "18:00", "fim": "24:00",
             "dias": [0, 1, 2, 3, 4, 5, 6], "pasta": "noite"},
        ],
    }


def _config_plano(valor):
    """Literal JS lido -> dado Python simples (dict/list)."""
    if isinstance(valor, dict):
        return {str(chave): _config_plano(filho)
                for chave, filho in valor.items()}
    if isinstance(valor, list):
        return [_config_plano(filho) for filho in valor
                if not isinstance(filho, _JSBuraco)]
    if isinstance(valor, _JSUndefined):
        return None
    return valor


def _problema_link_rede_editor(link):
    """Motivo p/ recusar link de rede no editor, ou None.

    Igual ao app (v3.2.2): botao de rede so nasce com
    http/https/mailto/tel; ftp:, www.exemplo.com e texto
    sem esquema NAO viram botao la - gravar assim seria
    salvar valor que o app ignora. Vazio = sem botao,
    escolha valida. Perigoso (javascript:/data:/...) idem.
    """
    if not isinstance(link, str):
        return "link nao e texto (%s)" % _repr_curto(link)
    texto = link.strip()
    if not texto:
        return None
    if _link_rede_perigoso(texto):
        return ("link perigoso %s (javascript:/data:/"
                "vbscript:/file: nao vale como rede; cole "
                "o link https completo da rede)"
                % _curto(texto, 80))
    if len(texto) > 2048:
        return ("link gigante (%d caracteres, teto 2048)"
                % len(texto))
    if any(c.isspace() for c in texto) or "<" in texto \
            or ">" in texto or '"' in texto:
        return ("link com espaco/caractere invalido %s "
                "(cole o link completo, sem espaco)"
                % _curto(texto, 80))
    m_esquema = re.match(
        r"([A-Za-z][A-Za-z0-9+.-]*):(.*)\Z", texto, re.S)
    if not m_esquema:
        return ("link sem esquema %s: o app so cria botao "
                "com http/https/mailto/tel (www./dominio "
                "sozinho nao aparece); cole o link "
                "completo, ex.: https://%s"
                % (_curto(texto, 80),
                   _curto(texto.lstrip("/"), 60)))
    esquema, resto = m_esquema.group(1).lower(), \
        m_esquema.group(2)
    if esquema not in ("http", "https", "mailto", "tel"):
        return ("link com esquema %s: %s: o app so cria "
                "botao com http/https/mailto/tel (esse "
                "botao nao apareceria); cole o link https "
                "completo da rede"
                % (esquema, _curto(texto, 80)))
    if not resto.strip("/"):
        return ("link incompleto %s: falta o endereco "
                "depois de %s:" % (_curto(texto, 80), esquema))
    return None


def _erros_surrogate_editor(config):
    """Erros nomeando surrogate solto/chave nao-texto.

    Surrogate solto nao grava em UTF-8: recusar nomeando o
    caminho (config.campoJose, config.redes.x, ...) em vez
    de crash UnicodeEncodeError no salvar (v3.2.2). Chave
    nao-texto viraria texto no JSON em silencio: idem.
    """
    erros = []
    total = [0]

    def visita(valor, caminho, nivel):
        if nivel > 40:
            return
        if isinstance(valor, str):
            if _tem_surrogate(valor):
                total[0] += 1
                if len(erros) < 20:
                    erros.append(
                        "%s: texto com surrogate solto "
                        "(caractere invalido, nao grava em "
                        "UTF-8; corrija com letras comuns/"
                        "emoji inteiro)" % caminho)
            return
        if isinstance(valor, dict):
            for chave, filho in valor.items():
                if not isinstance(chave, str):
                    total[0] += 1
                    if len(erros) < 20:
                        erros.append(
                            "%s: chave nao e texto (%s)"
                            % (caminho, _repr_curto(chave)))
                    continue
                if _tem_surrogate(chave):
                    total[0] += 1
                    if len(erros) < 20:
                        erros.append(
                            "%s: chave com surrogate solto "
                            "(caractere invalido)"
                            % caminho)
                visita(filho, "%s.%s" % (caminho, chave),
                       nivel + 1)
        elif isinstance(valor, (list, tuple)):
            for idx, filho in enumerate(valor):
                visita(filho, "%s[%d]" % (caminho, idx),
                       nivel + 1)

    visita(config, "config", 0)
    if total[0] > len(erros):
        erros.append(
            "config: e mais %d surrogate(s)/chave(s) "
            "invalida(s) alem dos nomeados acima"
            % (total[0] - len(erros)))
    return erros


def _texto_config_editor_tolerante(texto):
    """(texto2, notas, sentinela) p/ nao apagar o config.

    O parser puro (Resumo) declara incerteza com chave
    __proto__ (pura ou computada) e surrogate solto; o
    EDITOR nao pode abrir com padroes e apagar o resto ao
    salvar (v3.2.2 - rede chamada __proto__ que a propria
    GUI grava como ["__proto__"]: sumia na reabertura).
    Aqui, so p/ leitura do editor: chave __proto__ vira
    sentinela (restaurada depois, gravada de volta como
    ["__proto__"]: chave propria, sem mexer no
    prototipo) e escape surrogate solto vira U+FFFD
    nomeando. String/comentario com o mesmo texto nao e
    tocado. O resto continua fail-closed: expressao/
    codigo fora do literal segue incerto."""
    sentinela = "\x00__proto__editor"
    while sentinela in texto or \
            sentinela.replace("\x00", "\\u0000") in texto:
        sentinela += "x"
    chave_sentinela = '"\\u0000%s"' % sentinela[1:]
    saida = []
    notas_proto = {"computada": 0, "pura": 0}
    i = 0
    n = len(texto)
    ultimo_significativo = ""
    re_computada = re.compile(
        r"\[\s*(['\"])__proto__\1\s*\](\s*:)")
    re_pura_texto = re.compile(
        r"(['\"])__proto__\1(\s*:)")
    re_pura_id = re.compile(r"__proto__(\s*:)")
    re_surrogate = re.compile(
        r"\\u([dD][89aAbB][0-9a-fA-F]{2})"
        r"(?!\\u[dD][c-fC-F][0-9a-fA-F]{2})"
        r"|(?<!\\u[dD][89aAbB][0-9a-fA-F]{2})"
        r"\\u([dD][c-fC-F][0-9a-fA-F]{2})"
        r"|\\u\{([dD][89a-fA-F][0-9a-fA-F]{2})\}")
    surrogates = [0]
    while i < n:
        par = texto[i:i + 2]
        if par == "//":
            fim = texto.find("\n", i)
            fim = n if fim < 0 else fim
            saida.append(texto[i:fim])
            i = fim
            continue
        if par == "/*":
            fim = texto.find("*/", i + 2)
            fim = n if fim < 0 else fim + 2
            saida.append(texto[i:fim])
            i = fim
            continue
        c = texto[i]
        if c in ("'", '"') and \
                ultimo_significativo in ("{", ","):
            m_pura = re_pura_texto.match(texto, i)
            if m_pura:
                saida.append(chave_sentinela
                             + m_pura.group(2))
                notas_proto["pura"] += 1
                ultimo_significativo = ":"
                i = m_pura.end()
                continue
        if c in ("'", '"', "`"):
            # String/template: copia, trocando so escape
            # surrogate solto (o parser puro recusaria a
            # string inteira e o editor apagaria o resto).
            j = i + 1
            trecho = [c]
            while j < n:
                cj = texto[j]
                if cj == "\\" and j + 1 < n:
                    m_surr = re_surrogate.match(texto, j)
                    if m_surr:
                        trecho.append("\\ufffd")
                        surrogates[0] += 1
                        j = m_surr.end()
                        continue
                    trecho.append(texto[j:j + 2])
                    j += 2
                    continue
                trecho.append(cj)
                j += 1
                if cj == c:
                    break
                if cj == "\n" and c != "`":
                    break
            saida.append("".join(trecho))
            ultimo_significativo = c
            i = j
            continue
        if ultimo_significativo in ("{", ","):
            m_comp = re_computada.match(texto, i)
            if m_comp:
                saida.append(chave_sentinela
                             + m_comp.group(2))
                notas_proto["computada"] += 1
                ultimo_significativo = ":"
                i = m_comp.end()
                continue
            m_pura = re_pura_texto.match(texto, i) or \
                re_pura_id.match(texto, i)
            if m_pura:
                saida.append(chave_sentinela
                             + m_pura.group(m_pura.lastindex))
                notas_proto["pura"] += 1
                ultimo_significativo = ":"
                i = m_pura.end()
                continue
        saida.append(c)
        if not c.isspace():
            ultimo_significativo = c
        i += 1
    notas = []
    if notas_proto["computada"]:
        notas.append(
            "config.js: %d chave(s) [\"__proto__\"] "
            "preservada(s) como chave propria (ex.: rede "
            "chamada __proto__); ao salvar grava igual, "
            "sem mexer no prototipo"
            % notas_proto["computada"])
    if notas_proto["pura"]:
        notas.append(
            "config.js: %d chave(s) __proto__ pura(s) "
            "preservada(s) pelo editor; ao salvar grava "
            "como [\"__proto__\"] (chave propria, sem "
            "mexer no prototipo) - confira o campo"
            % notas_proto["pura"])
    if surrogates[0]:
        campos_surr = _avisos_surrogate_config(texto)
        detalhe = (" (" + "; ".join(campos_surr[:3]) + ")"
                   if campos_surr else "")
        notas.append(
            "config.js: %d surrogate(s) solto(s) trocado(s) "
            "por U+FFFD no editor%s; o resto do config foi "
            "preservado (nao abriu com padroes)"
            % (surrogates[0], detalhe))
    return "".join(saida), notas, sentinela


def _restaurar_sentinela_proto(valor, sentinela):
    if isinstance(valor, dict):
        return {
            ("__proto__" if chave == sentinela else chave):
            _restaurar_sentinela_proto(filho, sentinela)
            for chave, filho in valor.items()}
    if isinstance(valor, list):
        return [_restaurar_sentinela_proto(filho, sentinela)
                for filho in valor]
    return valor


def _valor_editor_curto(valor):
    """Valor p/ dialogo arquivo/digitado -> gravado."""
    if isinstance(valor, bool):
        return "true" if valor else "false"
    if valor is None:
        return "null"
    if isinstance(valor, (int, float)):
        return _js_numero_texto(valor) \
            if valor == valor and valor not in (
                float("inf"), float("-inf")) \
            else str(valor)
    if isinstance(valor, str):
        return _repr_curto(valor)
    try:
        texto = json.dumps(valor, ensure_ascii=False,
                           default=str)
    except (TypeError, ValueError):
        texto = str(valor)
    return _curto(texto, 120)


def _efeitos_confirmacao_editor(original, coletado,
                                invalidos, erro, avisos):
    """Linhas campo: arquivo/digitado -> gravado/vale.

    Confirmacao do SALVAR (v3.2.2): cada campo invalido/
    aviso nomeia o valor que estava no arquivo (ou o
    digitado, no aviso de fuso) e o valor que vai gravar
    e valer no motor/app - nunca so "substituir pelo
    valor da tela" sem dizer qual."""
    linhas = []
    if erro:
        linhas.append(
            "%s -> gravado: o valor mostrado na tela "
            "(original completo fica no backup em "
            "backups/)" % erro)

    def busca(raiz, caminho):
        atual = raiz
        for parte in caminho:
            if isinstance(parte, int):
                if not isinstance(atual, list) or \
                        not 0 <= parte < len(atual):
                    return None, False
                atual = atual[parte]
            else:
                if not isinstance(atual, dict) or \
                        parte not in atual:
                    return None, False
                atual = atual[parte]
        return atual, True

    for invalido in invalidos or []:
        m_campo = re.match(
            r"config((?:\.[A-Za-z0-9_]+|\[\d+\])*)"
            r"(?:\.[^:\[]+)?:", invalido)
        caminho = []
        rotulo = None
        if m_campo:
            bruto = m_campo.group(0)[:-1]
            rotulo = bruto
            for parte in re.findall(
                    r"\.([A-Za-z0-9_]+)|\[(\d+)\]", bruto):
                caminho.append(
                    parte[0] if parte[0]
                    else int(parte[1]))
            # redes/cores: subchave pode ter qualquer nome
            m_sub = re.match(
                r"config\.(redes|cores)\.([^:]+):",
                invalido)
            if m_sub:
                caminho = [m_sub.group(1), m_sub.group(2)]
                rotulo = "config.%s.%s" % (
                    m_sub.group(1), m_sub.group(2))
        valor_arquivo, tem_arquivo = busca(
            original, caminho) if caminho else (None, False)
        valor_gravado, tem_gravado = busca(
            coletado, caminho) if caminho else (None, False)
        if rotulo and tem_gravado:
            linhas.append(
                "%s: arquivo %s -> gravado %s (vale %s "
                "no motor/app) [%s]"
                % (rotulo,
                   _valor_editor_curto(valor_arquivo)
                   if tem_arquivo else "(ausente)",
                   _valor_editor_curto(valor_gravado),
                   _valor_editor_curto(valor_gravado),
                   invalido))
        else:
            linhas.append(
                "%s -> gravado: valor corrigido na tela "
                "[%s]" % (rotulo or "config", invalido))
    for aviso in avisos or []:
        if "fusoRadio" in aviso and isinstance(
                coletado, dict):
            linhas.append(
                "config.fusoRadio: digitado %s -> gravado "
                "como digitado; vale esse fuso se o "
                "navegador reconhecer, senao vale %s "
                "(confira no app) [%s]"
                % (_valor_editor_curto(
                    coletado.get("fusoRadio")),
                   FUSO_RADIO_PADRAO, aviso))
        else:
            linhas.append(
                "%s -> gravado como digitado (vale "
                "declarado no aviso)" % aviso)
    return linhas


def carregar_config_editor(base):
    """(config, erro_ou_None, existe) p/ o editor (v3.2.0).

    Parte do config lido (desconhecidos preservados) e
    completa campo conhecido ausente com o padrao. Config
    ilegivel/incerto: devolve padroes + erro nomeado; salvar
    grava por cima COM backup do original (nada some sem
    copia), declarado na tela. __proto__/surrogate solto
    NAO apaga o resto (v3.2.2): preserva nomeando em erro
    (confirmacao do salvar lista o efeito)."""
    base = Path(base)
    caminho = base / "config.js"
    padroes = config_padrao_v320()
    if not caminho.is_file():
        return padroes, None, False
    try:
        with open(caminho, encoding="utf-8",
                  errors="replace") as arquivo_config:
            texto = arquivo_config.read(TETO_CONFIG_CHARS + 1)
    except OSError as erro:
        return padroes, ("config.js ilegivel (%s): editor "
                         "abriu com os padroes; salvar grava "
                         "com backup do original." % erro), True
    estado, config, _avisos = _config_objeto_literal(texto)
    nota_preservacao = None
    if estado != "ok" or not isinstance(config, dict):
        # __proto__/surrogate nao apaga o config (v3.2.2):
        # tenta a leitura tolerante do editor; so o que
        # continuar incerto (expressao/codigo) cai nos
        # padroes, com confirmacao antes de gravar.
        texto_tol, notas_tol, sentinela = \
            _texto_config_editor_tolerante(texto)
        if notas_tol:
            estado_tol, config_tol, _av_tol = \
                _config_objeto_literal(texto_tol)
            if estado_tol == "ok" and isinstance(
                    config_tol, dict):
                config = config_tol
                nota_preservacao = "; ".join(notas_tol)
                plano_bruto = _restaurar_sentinela_proto(
                    _config_plano(config), sentinela)
                plano = plano_bruto
                for campo, padrao in padroes.items():
                    if campo not in config or isinstance(
                            config.get(campo),
                            _JSUndefined):
                        plano[campo] = copy.deepcopy(padrao)
                    elif isinstance(padrao, dict) and \
                            isinstance(plano.get(campo),
                                       dict):
                        bruto_campo = config.get(campo)
                        for sub, sub_padrao in \
                                padrao.items():
                            if not isinstance(
                                    bruto_campo, dict) or \
                                    sub not in bruto_campo \
                                    or isinstance(
                                        bruto_campo.get(sub),
                                        _JSUndefined):
                                plano[campo][sub] = \
                                    copy.deepcopy(sub_padrao)
                return plano, nota_preservacao, True
        return padroes, (
            "config.js nao e objeto literal puro legivel "
            "(codigo fora do literal/expressao/sintaxe): "
            "editor abriu com os padroes e campos "
            "desconhecidos NAO puderam ser preservados; "
            "salvar grava o novo config com backup datado "
            "do original em backups/."), True
    plano = _config_plano(config)
    for campo, padrao in padroes.items():
        # Ausente/undefined = padrao declarado; null
        # PRESENTE e tipo errado nomeado na tela, nao
        # conversao silenciosa para o padrao (v3.2.1).
        if campo not in config or isinstance(
                config.get(campo), _JSUndefined):
            plano[campo] = copy.deepcopy(padrao)
        elif isinstance(padrao, dict) and isinstance(
                plano.get(campo), dict):
            bruto_campo = config.get(campo)
            for sub, sub_padrao in padrao.items():
                if not isinstance(bruto_campo, dict) or \
                        sub not in bruto_campo or isinstance(
                            bruto_campo.get(sub),
                            _JSUndefined):
                    plano[campo][sub] = copy.deepcopy(
                        sub_padrao)
    return plano, None, True


def validar_config_editor(config):
    """(erros, avisos) nomeando o campo (v3.2.0).

    Erro bloqueia salvar; aviso grava declarado (fuso de
    regiao conhecida fora da tabela, por exemplo). Campo
    desconhecido nao e erro: preservado como veio."""
    erros = []
    avisos = []
    if not isinstance(config, dict):
        return ["config: esperado objeto de campos"], []
    erros.extend(_erros_surrogate_editor(config))
    padroes = config_padrao_v320()
    for campo in padroes:
        if campo in ("cores", "redes", "insercoesAutomaticas",
                     "blocos"):
            continue
        if campo not in config:
            erros.append("config.%s: campo ausente" % campo)
            continue
        problema = _problema_campo_v320(campo, config[campo])
        if problema:
            erros.append("config.%s: %s" % (campo, problema))
    nome = config.get("nome")
    if isinstance(nome, str) and not nome.strip():
        erros.append("config.nome: nome da radio vazio "
                     "(preencha o nome; ele sincroniza "
                     "manifest e titulo da pagina)")
    if isinstance(nome, str) and len(nome) > 120:
        erros.append("config.nome: nome longo demais "
                     "(%d caracteres, teto 120)" % len(nome))
    slogan = config.get("slogan")
    if isinstance(slogan, str) and len(slogan) > 200:
        erros.append("config.slogan: slogan longo demais "
                     "(%d caracteres, teto 200)" % len(slogan))
    fuso = config.get("fusoRadio")
    if isinstance(fuso, str) and not fuso.strip():
        erros.append(
            "config.fusoRadio: fuso vazio (o motor cairia "
            "no padrao %s em silencio; escolha da lista, "
            "ex.: America/Fortaleza)" % FUSO_RADIO_PADRAO)
    elif isinstance(fuso, str) and len(fuso) > 64:
        erros.append(
            "config.fusoRadio: fuso gigante (%d "
            "caracteres, teto 64 do motor; escolha da "
            "lista, ex.: America/Fortaleza)" % len(fuso))
    elif isinstance(fuso, str) and fuso:
        if fuso.lower() in _FUSOS_INVALIDOS_INTL:
            erros.append(
                "config.fusoRadio: %s nao e aceito pelo "
                "navegador (Intl); escolha da lista (ex.: "
                "America/Fortaleza, UTC) ou offset ate "
                "+23:59" % _repr_curto(fuso))
        elif fuso.lower() in _FUSOS_INTL or \
                _fuso_offset_valido(fuso):
            pass
        else:
            m_regiao = re.fullmatch(
                r"([A-Za-z]+)/[A-Za-z0-9_+-]+"
                r"(?:/[A-Za-z0-9_+-]+)?", fuso)
            if m_regiao and m_regiao.group(1).lower() \
                    in _FUSO_REGIOES:
                avisos.append(
                    "config.fusoRadio %s: regiao conhecida "
                    "fora da tabela de aliases; grava como "
                    "digitado, mas o Resumo declara incerteza "
                    "ate confirmar no app." % _curto(fuso, 80))
            else:
                erros.append(
                    "config.fusoRadio: %s nao e fuso IANA "
                    "conhecido nem offset (+03:00); escolha "
                    "da lista (ex.: America/Fortaleza)"
                    % _repr_curto(fuso))
    cores = config.get("cores")
    if not isinstance(cores, dict):
        erros.append("config.cores: esperado objeto de cores")
    else:
        for sub in padroes["cores"]:
            valor_cor = cores.get(sub)
            if not isinstance(valor_cor, str) or not \
                    re.fullmatch(r"#[0-9a-fA-F]{6}",
                                 valor_cor or ""):
                erros.append(
                    "config.cores.%s: cor invalida %s "
                    "(esperado #rrggbb, ex.: #0b1220)"
                    % (sub, _repr_curto(valor_cor)))
    redes = config.get("redes")
    if not isinstance(redes, dict):
        erros.append("config.redes: esperado objeto "
                     "nome -> link")
    else:
        if len(redes) > 50:
            erros.append(
                "config.redes: %d redes acima do teto de "
                "50 botoes do app (o resto nao apareceria; "
                "apague redes)" % len(redes))
        for nome_rede, link in redes.items():
            if not isinstance(nome_rede, str) or \
                    not nome_rede.strip():
                erros.append("config.redes: rede sem nome")
                continue
            problema_link = _problema_link_rede_editor(link)
            if problema_link:
                erros.append("config.redes.%s: %s"
                             % (nome_rede, problema_link))
    vinheta_pasta = config.get("vinhetaPasta")
    if isinstance(vinheta_pasta, str) and (
            ".." in vinheta_pasta.replace("\\", "/")
            .split("/")):
        erros.append("config.vinhetaPasta: pasta com .. "
                     "nao vale (%s)" % _curto(vinheta_pasta, 80))
    insercoes = config.get("insercoesAutomaticas")
    if not isinstance(insercoes, list):
        erros.append("config.insercoesAutomaticas: esperado "
                     "lista de regras {pasta, aCadaMusicas}")
    else:
        if len(insercoes) > 1000:
            erros.append(
                "config.insercoesAutomaticas: %d regras "
                "acima do teto de 1.000 do motor (o resto "
                "seria ignorado; apague regras)"
                % len(insercoes))
        for idx, regra in enumerate(insercoes):
            if not isinstance(regra, dict):
                erros.append(
                    "config.insercoesAutomaticas[%d]: esperado "
                    "objeto {pasta, aCadaMusicas}" % idx)
                continue
            pasta_regra = regra.get("pasta")
            if isinstance(pasta_regra, str) and \
                    len(pasta_regra) > 1000:
                erros.append(
                    "config.insercoesAutomaticas[%d].pasta: "
                    "pasta gigante (%d caracteres, teto "
                    "1.000)" % (idx, len(pasta_regra)))
            if not isinstance(pasta_regra, str) or not \
                    pasta_regra.strip() or ".." in \
                    pasta_regra.replace("\\", "/").split("/"):
                erros.append(
                    "config.insercoesAutomaticas[%d].pasta: "
                    "pasta invalida %s"
                    % (idx, _repr_curto(pasta_regra)))
            a_cada = regra.get("aCadaMusicas")
            if isinstance(a_cada, bool) or not isinstance(
                    a_cada, (int, float)) or a_cada != a_cada \
                    or a_cada in (float("inf"),
                                  float("-inf")) \
                    or int(a_cada) != a_cada or a_cada < 1:
                erros.append(
                    "config.insercoesAutomaticas[%d]."
                    "aCadaMusicas: inteiro >= 1, veio %s"
                    % (idx, _repr_curto(a_cada)))
    blocos = config.get("blocos")
    if not isinstance(blocos, list) or not blocos:
        erros.append("config.blocos: esperado lista com "
                     "pelo menos 1 bloco {nome, inicio, fim, "
                     "dias, pasta}")
    else:
        if len(blocos) > 1000:
            erros.append(
                "config.blocos: %d blocos acima do teto "
                "de 1.000 do motor (o resto seria "
                "ignorado; apague blocos)" % len(blocos))
        for idx, bloco in enumerate(blocos):
            if not isinstance(bloco, dict):
                erros.append("config.blocos[%d]: esperado "
                             "objeto do bloco" % idx)
                continue
            rotulo = "config.blocos[%d]" % idx
            if not isinstance(bloco.get("nome"), str) or not \
                    str(bloco.get("nome")).strip():
                erros.append("%s.nome: nome do bloco vazio"
                             % rotulo)
            if _horario_bloco(bloco.get("inicio"),
                              False) is None:
                erros.append(
                    "%s.inicio: horario invalido %s "
                    "(esperado HH:MM, ex.: 05:00)"
                    % (rotulo, _repr_curto(bloco.get("inicio"))))
            if _horario_bloco(bloco.get("fim"), True) is None:
                erros.append(
                    "%s.fim: horario invalido %s (esperado "
                    "HH:MM ou 24:00)"
                    % (rotulo, _repr_curto(bloco.get("fim"))))
            if isinstance(bloco.get("nome"), str) and \
                    len(bloco["nome"]) > 200:
                erros.append(
                    "%s.nome: nome gigante (%d caracteres, "
                    "teto 200)" % (rotulo,
                                   len(bloco["nome"])))
            dias = bloco.get("dias")
            if not isinstance(dias, list) or not dias or any(
                    isinstance(d, bool)
                    or not isinstance(d, (int, float))
                    or d != d or d in (float("inf"),
                                       float("-inf"))
                    or int(d) != d or not 0 <= d <= 6
                    for d in dias):
                erros.append(
                    "%s.dias: esperado lista de dias 0..6 "
                    "(0=domingo), veio %s"
                    % (rotulo, _repr_curto(dias)))
            pasta_bloco = bloco.get("pasta")
            if isinstance(pasta_bloco, str) and \
                    len(pasta_bloco) > 1000:
                erros.append(
                    "%s.pasta: pasta gigante (%d "
                    "caracteres, teto 1.000)"
                    % (rotulo, len(pasta_bloco)))
            if not isinstance(pasta_bloco, str) or not \
                    pasta_bloco.strip() or ".." in \
                    pasta_bloco.replace("\\", "/").split("/"):
                erros.append("%s.pasta: pasta invalida %s"
                             % (rotulo,
                                _repr_curto(pasta_bloco)))
            # Sobrescritas conhecidas do bloco valem a mesma
            # regra do campo geral (tabela canonica v3.2.2:
            # fracao/janela/supressao/repeticao inteiros,
            # vinhetaPasta longa corta no motor = problema
            # aqui); desconhecida preserva.
            for campo in bloco:
                if campo in ("nome", "inicio", "fim", "dias",
                             "pasta"):
                    continue
                problema = _problema_campo_v320(
                    campo, bloco[campo])
                if problema:
                    erros.append("%s.%s: %s"
                                 % (rotulo, campo, problema))
                if campo == "vinhetaPasta" and isinstance(
                        bloco[campo], str) and ".." in \
                        bloco[campo].replace(
                            "\\", "/").split("/"):
                    erros.append(
                        "%s.vinhetaPasta: pasta com .. nao "
                        "vale (%s)"
                        % (rotulo,
                           _curto(bloco[campo], 80)))
    return erros, avisos


def texto_config_editor(config):
    """config.js gravado pelo editor (v3.2.0).

    Literal puro relido pelo Resumo/motor; cabecalho declara
    que comentarios anteriores nao foram preservados (o
    original fica no backup) e desconhecidos foram."""
    cabecalho = (
        "/* config.js - Radio GitHub Automatica %s.\n"
        " * Gravado pela ferramenta (abas Radio/aparencia e\n"
        " * Grade automatica). Editar na ferramenta NAO grava\n"
        " * sozinho: so o botao SALVAR CONFIGURACAO grava,\n"
        " * com backup datado do anterior em backups/.\n"
        " * Comentarios do arquivo anterior NAO foram\n"
        " * preservados nesta gravacao (o original completo\n"
        " * esta no backup); campos desconhecidos foram\n"
        " * preservados como estavam. Nome/slogan/logo,\n"
        " * manifest e titulo da pagina sao sincronizados\n"
        " * pela ferramenta num lugar so. Mantenha a forma\n"
        " * window.RADIO_CONFIG = { ...literal... }; para o\n"
        " * Resumo ler com certeza. */\n" % VERSAO)
    return (cabecalho + "window.RADIO_CONFIG = "
            + _json_grade(config) + ";\n")


def _motivo_png_editor_inutil(dados):
    """Motivo nomeado se a logo escolhida e PNG inutil.

    Editor recusa nomeando (v3.2.2): nao-PNG, truncado,
    CRC de chunk errado, sem IDAT/IDAT vazio, dimensao
    absurda, lixo depois do IEND, IHDR/PLTE/zlib
    invalidos (_png_estrutura_inutil, mesma regra do
    Resumo). None = PNG de verdade."""
    if len(dados) < 45 or not dados.startswith(
            b"\x89PNG\r\n\x1a\n") or dados[12:16] != b"IHDR":
        return ("nao e PNG de verdade (vazio/texto/outro "
                "formato com nome .png)")
    largura = int.from_bytes(dados[16:20], "big")
    altura = int.from_bytes(dados[20:24], "big")
    if largura <= 0 or altura <= 0:
        return "PNG com dimensao invalida (%dx%d)" % (
            largura, altura)
    if largura > 10000 or altura > 10000:
        return ("PNG com dimensao absurda (%dx%d: nao "
                "carrega como logo; reduza a imagem)"
                % (largura, altura))
    import binascii as _binascii_editor
    pos = 8
    tem_idat = False
    viu_iend = False
    primeiro = True
    while pos + 12 <= len(dados):
        tam = int.from_bytes(dados[pos:pos + 4], "big")
        tipo = dados[pos + 4:pos + 8]
        fim = pos + 12 + tam
        if fim > len(dados):
            return ("PNG truncado (chunk %s cortado: nao "
                    "carrega no navegador)"
                    % tipo.decode("ascii", "replace"))
        if primeiro and (tipo != b"IHDR" or tam != 13):
            return "PNG com IHDR invalido (primeiro chunk)"
        primeiro = False
        crc_lido = int.from_bytes(
            dados[pos + 8 + tam:fim], "big")
        crc_real = _binascii_editor.crc32(
            dados[pos + 4:pos + 8 + tam]) & 0xffffffff
        if crc_lido != crc_real:
            return ("PNG com CRC do chunk %s errado "
                    "(arquivo corrompido: o navegador "
                    "recusa)"
                    % tipo.decode("ascii", "replace"))
        if tipo == b"IDAT" and tam > 0:
            tem_idat = True
        elif tipo == b"IEND":
            viu_iend = True
            if fim != len(dados):
                return ("PNG com lixo depois do fim IEND "
                        "(%d bytes a mais: arquivo "
                        "colado/corrompido)"
                        % (len(dados) - fim))
            break
        pos = fim
    if not viu_iend:
        return ("PNG truncado (sem o fim IEND: nao "
                "carrega no navegador)")
    if not tem_idat:
        return ("PNG sem imagem (sem IDAT com dados: "
                "presente mas inutil, nao mostra nada)")
    return _png_estrutura_inutil(dados, largura, altura)


def _png_editor_valido(dados):
    """(largura, altura) se PNG de verdade, senao None."""
    if _motivo_png_editor_inutil(dados):
        return None
    return (int.from_bytes(dados[16:20], "big"),
            int.from_bytes(dados[20:24], "big"))


def _config_editor_canonico(config):
    """Copia com minutos/dias na forma que o motor vale.

    Minutos duplicados/desordenados deduplicam/ordenam
    no motor sem aviso (tabela canonica): gravar a forma
    canonica, nao a digitada crua (v3.2.2). Dias idem."""
    canonico = copy.deepcopy(config)
    for campo in _CAMPOS_MINUTOS_V320:
        valor = canonico.get(campo)
        if isinstance(valor, list):
            canonico[campo] = sorted(
                {int(m) for m in valor})
    blocos = canonico.get("blocos")
    if isinstance(blocos, list):
        for bloco in blocos:
            if not isinstance(bloco, dict):
                continue
            if isinstance(bloco.get("dias"), list):
                bloco["dias"] = sorted(
                    {int(d) for d in bloco["dias"]})
            for campo in _CAMPOS_MINUTOS_V320:
                valor = bloco.get(campo)
                if isinstance(valor, list):
                    bloco[campo] = sorted(
                        {int(m) for m in valor})
    return canonico


def salvar_config_editor(base, config, logo_origem=None):
    """Grava config + manifest + index + logo (v3.2.0).

    Devolve (backups, avisos). Validacao fail-closed
    nomeando o campo; backups datados ANTES de gravar
    qualquer arquivo; falha no meio tenta restaurar os
    originais dos bytes guardados. Logo escolhida tem de
    ser PNG de verdade (copia para logo/logo.png)."""
    base = Path(base)
    erros, avisos = validar_config_editor(config)
    if erros:
        raise ValueError(
            "configuracao invalida, nada gravado:\n- "
            + "\n- ".join(erros))
    # Prepara tudo antes de tocar no disco.
    config = _config_editor_canonico(config)
    nome_radio = str(config["nome"]).strip()
    cor_fundo = config["cores"]["fundo"]
    novo_config = texto_config_editor(config)
    caminho_manifest = base / "manifest.webmanifest"
    novo_manifest = None
    if caminho_manifest.is_file():
        try:
            manifesto = json.loads(_ler_texto_teto(
                caminho_manifest, 262144))
            if not isinstance(manifesto, dict):
                raise ValueError("manifest nao e objeto")
        except (OSError, ValueError):
            manifesto = {}
            avisos.append(
                "manifest.webmanifest ilegivel: regravado "
                "com nome/tema/icones padrao (original no "
                "backup).")
        manifesto["name"] = nome_radio
        manifesto["short_name"] = nome_radio[:30]
        manifesto["theme_color"] = cor_fundo
        manifesto["background_color"] = cor_fundo
        manifesto.setdefault("lang", "pt-BR")
        manifesto.setdefault("start_url", ".")
        manifesto.setdefault("scope", ".")
        manifesto.setdefault("display", "standalone")
        if not manifesto.get("icons"):
            manifesto["icons"] = [
                {"purpose": "any", "sizes": "192x192",
                 "src": "icons/icon-192.png",
                 "type": "image/png"},
                {"purpose": "any", "sizes": "512x512",
                 "src": "icons/icon-512.png",
                 "type": "image/png"},
                {"purpose": "maskable", "sizes": "512x512",
                 "src": "icons/icon-512.png",
                 "type": "image/png"},
            ]
        novo_manifest = json.dumps(
            manifesto, ensure_ascii=False, indent=2) + "\n"
    else:
        avisos.append(
            "manifest.webmanifest ausente: nao foi criado "
            "pelo salvar (restaure o do pacote); nome "
            "sincronizado so no config/titulo.")
    caminho_index = base / "index.html"
    novo_index = None
    if caminho_index.is_file():
        indice = _ler_texto_teto(caminho_index, 1_000_000)
        titulo_html = (nome_radio.replace("&", "&amp;")
                       .replace("<", "&lt;")
                       .replace(">", "&gt;"))
        if re.search(r"<title>.*?</title>", indice,
                     re.IGNORECASE | re.DOTALL):
            indice = re.sub(
                r"<title>.*?</title>",
                "<title>%s</title>" % titulo_html, indice,
                count=1, flags=re.IGNORECASE | re.DOTALL)
        else:
            indice = re.sub(
                r"(<head[^>]*>)",
                r"\1\n<title>%s</title>" % titulo_html, indice,
                count=1, flags=re.IGNORECASE)
            avisos.append(
                "index.html sem <title>: titulo inserido "
                "com o nome da radio.")
        indice = re.sub(
            r'(<meta[^>]+name=["\']theme-color["\'][^>]+'
            r'content=["\'])[^"\']*(["\'])',
            r"\g<1>%s\g<2>" % cor_fundo, indice, count=1,
            flags=re.IGNORECASE)
        novo_index = indice
    else:
        avisos.append(
            "index.html ausente: titulo nao sincronizado "
            "(restaure o index do pacote).")
    dados_logo = None
    if logo_origem:
        origem = Path(logo_origem)
        try:
            dados_logo = origem.read_bytes()
        except OSError as erro:
            raise ValueError(
                "logo escolhida ilegivel (%s): nada gravado"
                % erro)
        if len(dados_logo) > 10_000_000:
            raise ValueError(
                "logo escolhida gigante (>10 MB): reduza a "
                "imagem; nada gravado")
        motivo_logo = _motivo_png_editor_inutil(dados_logo)
        if motivo_logo:
            raise ValueError(
                "logo escolhida recusada (%s): %s. "
                "O app usa logo/logo.png; converta para "
                "PNG de verdade e escolha de novo. "
                "Nada gravado."
                % (_nome_seguro(origem.name), motivo_logo))
    # Backups antes de gravar; bytes originais p/ rollback.
    alvos = [(base / "config.js", novo_config, "config",
              ".js")]
    if novo_manifest is not None:
        alvos.append((caminho_manifest, novo_manifest,
                      "manifest", ".webmanifest"))
    if novo_index is not None:
        alvos.append((caminho_index, novo_index, "index",
                      ".html"))
    backups = []
    originais = {}
    for destino, _conteudo, prefixo, extensao in alvos:
        if destino.is_file() and not _eh_link(destino):
            originais[destino] = destino.read_bytes()
            backups.append(_backup_datado(
                base, destino, prefixo, extensao))
    destino_logo = base / "logo" / "logo.png"
    if dados_logo is not None and destino_logo.is_file() \
            and not _eh_link(destino_logo):
        originais[destino_logo] = destino_logo.read_bytes()
        backups.append(_backup_datado(
            base, destino_logo, "logo", ".png"))
    try:
        for destino, conteudo, _prefixo, _ext in alvos:
            _gravar_atomico(destino, conteudo)
        if dados_logo is not None:
            destino_logo.parent.mkdir(exist_ok=True)
            fd_logo, tmp_logo = tempfile.mkstemp(
                dir=str(destino_logo.parent),
                prefix="logo.", suffix=".tmp")
            try:
                with os.fdopen(fd_logo, "wb") as arq_logo:
                    arq_logo.write(dados_logo)
                    arq_logo.flush()
                    os.fsync(arq_logo.fileno())
                os.replace(tmp_logo, destino_logo)
            except BaseException:
                try:
                    os.unlink(tmp_logo)
                except OSError:
                    pass
                raise
    except BaseException:
        # Rollback best-effort dos originais guardados.
        for destino, dados_originais in originais.items():
            try:
                fd_rb, tmp_rb = tempfile.mkstemp(
                    dir=str(destino.parent),
                    prefix=destino.name + ".", suffix=".tmp")
                with os.fdopen(fd_rb, "wb") as arq_rb:
                    arq_rb.write(dados_originais)
                os.replace(tmp_rb, destino)
            except OSError:
                pass
        raise
    return backups, avisos


def previa_linha_dia(base, config, data=None):
    """(texto, ok) previa da linha do dia pelo motor (v3.2.0).

    Usa o motor.js do projeto via node quando disponivel,
    com o config EDITADO (ainda nao salvo) + grade.js e
    eventos salvos, sem gravar nada no projeto. Sem node/
    motor/grade ou com erro: declara indisponivel nomeando
    o motivo, nunca inventa a linha."""
    base = Path(base).resolve()
    node = shutil.which("node")
    if not node:
        return ("Previa indisponivel: node nao encontrado "
                "neste PC (o motor roda no navegador do "
                "ouvinte). Salve e confira no app/previa "
                "local; nada foi gravado pela previa."), False
    for rel in ("motor.js", "grade.js"):
        if not (base / rel).is_file():
            return ("Previa indisponivel: %s ausente no "
                    "projeto (restaure/gere antes). Nada foi "
                    "gravado pela previa." % rel), False
    if data is None:
        data = datetime.now()
    script = (
        "global.window = global;\n"
        "const fs = require('fs');\n"
        "const base = process.argv[2];\n"
        "const config = JSON.parse(fs.readFileSync("
        "process.argv[3], 'utf8'));\n"
        "require(base + '/grade.js');\n"
        "try { require(base + '/programacao.js'); } "
        "catch (e) {}\n"
        "if (window.RADIO_PROGRAMACAO && "
        "Array.isArray(window.RADIO_PROGRAMACAO.eventos)) "
        "config.eventos = window.RADIO_PROGRAMACAO.eventos;\n"
        "const motor = require(base + '/motor.js');\n"
        "const linha = motor.construirLinhaDoTempo(config, "
        "window.RADIO_GRADE, %d, %d, %d);\n"
        "const tipos = {};\n"
        "linha.forEach(i => { tipos[i.tipo] = "
        "(tipos[i.tipo] || 0) + 1; });\n"
        "const fmt = s => { s = Math.floor(s); return "
        "String(Math.floor(s/3600)).padStart(2,'0') + ':' + "
        "String(Math.floor(s%%3600/60)).padStart(2,'0') + "
        "':' + String(s%%60).padStart(2,'0'); };\n"
        "console.log(JSON.stringify({total: linha.length, "
        "tipos: tipos, primeiros: linha.slice(0, 14).map(i => "
        "fmt(i.inicio) + ' ' + i.tipo + ' ' + "
        "(i.titulo || i.arquivo || ''))}));\n"
        % (data.year, data.month, data.day))
    with tempfile.TemporaryDirectory() as td:
        caminho_script = Path(td) / "previa.js"
        caminho_config = Path(td) / "config.json"
        caminho_script.write_text(script, encoding="utf-8")
        caminho_config.write_text(
            json.dumps(config, ensure_ascii=False),
            encoding="utf-8")
        try:
            resultado = subprocess.run(
                [node, str(caminho_script), str(base),
                 str(caminho_config)],
                capture_output=True, text=True, timeout=30)
        except (OSError, subprocess.SubprocessError) as erro:
            return ("Previa indisponivel: node falhou (%s). "
                    "Nada foi gravado pela previa."
                    % _curto(str(erro), 160)), False
    if resultado.returncode != 0:
        return ("Previa indisponivel: motor recusou (%s). "
                "Confira o config editado; nada foi gravado "
                "pela previa."
                % _curto(resultado.stderr.strip()
                         .splitlines()[-1]
                         if resultado.stderr.strip() else
                         "sem detalhe", 200)), False
    try:
        dados = json.loads(resultado.stdout.strip()
                           .splitlines()[-1])
    except (ValueError, IndexError):
        return ("Previa indisponivel: resposta do motor "
                "ilegivel. Nada foi gravado pela previa."), \
            False
    tipos_txt = ", ".join(
        "%s %d" % (tipo, qtd)
        for tipo, qtd in sorted(dados.get("tipos", {})
                                .items()))
    linhas = [
        "Previa da linha do dia %02d/%02d/%d pelo motor "
        "(config editado, ainda NAO salvo; eventos e grade "
        "salvos): %d itens (%s)."
        % (data.day, data.month, data.year,
           dados.get("total", 0), tipos_txt),
    ] + ["  " + _curto(item, 140)
         for item in dados.get("primeiros", [])]
    return "\n".join(linhas), True


def abrir_gui(base, _teste=None):
    import tkinter as tk
    from tkinter import filedialog, messagebox, scrolledtext, ttk

    base = Path(base)
    janela = tk.Tk()
    janela.title("Montar Programacao %s - Radio GitHub Automatica"
                 % VERSAO)
    janela.geometry("980x660")
    janela.minsize(760, 540)

    def rotulo_quebravel(pai, texto, **kwargs):
        """Label que quebra linha na largura real (nunca corta a coluna)."""
        rotulo = tk.Label(pai, text=texto, anchor="w", justify="left",
                          **kwargs)

        def ajustar(evento):
            largura = max(160, evento.width - 4)
            if int(rotulo.cget("wraplength") or 0) != largura:
                rotulo.config(wraplength=largura)
        rotulo.bind("<Configure>", ajustar)
        return rotulo

    rotulo_quebravel(janela, "Pasta da radio: " + str(base)).pack(
        fill="x", padx=12, pady=(10, 2))
    rotulo_quebravel(
        janela, "Editar nao grava sozinho: programacao.js so muda em "
                "\"SALVAR PROGRAMACAO\"; config.js/manifest/titulo/"
                "logo so em \"SALVAR CONFIGURACAO\"; grade.js so em "
                "\"Gerar grade.js\" (backups em backups/).",
        fg="#555555").pack(fill="x", padx=12)

    abas = ttk.Notebook(janela)
    abas.pack(fill="both", expand=True, padx=12, pady=10)
    aba_prog = tk.Frame(abas)
    aba_radio = tk.Frame(abas)
    aba_grade_auto = tk.Frame(abas)
    aba_grade = tk.Frame(abas)
    abas.add(aba_prog, text="  Programacao (eventos)  ")
    abas.add(aba_radio, text="  Radio/aparencia  ")
    abas.add(aba_grade_auto, text="  Grade automatica  ")
    abas.add(aba_grade, text="  Grade e previa  ")

    # ------------------------------------------------ aba Grade e previa
    barra = ttk.Progressbar(aba_grade, mode="determinate")
    barra.pack(fill="x", padx=12, pady=10)
    status = rotulo_quebravel(aba_grade, "Pronto.")
    status.pack(fill="x", padx=12)
    log = scrolledtext.ScrolledText(aba_grade, height=14, width=60,
                                    wrap="word")
    log.pack(fill="both", expand=True, padx=12, pady=10)

    estado = {"servidor": None, "ocupado": False, "tipo_ocupado": None,
              "cancelar": False, "fechar_pendente": False,
              "editou_durante": False,
              # Corrida fechar x dialogo (v1.6): dialogo modal roda
              # laco de eventos aninhado - a operacao pode terminar
              # durante o dialogo de fechar, e o X pode chegar
              # durante qualquer dialogo. dialogos conta os abertos;
              # fechar_registrado guarda o X que chegou com dialogo
              # aberto para processar ao sair dele, sem iniciar
              # operacao nova nem perder o fechamento.
              "dialogos": 0, "fechar_registrado": False,
              # v1.8: continuacao do salvar espera dialogo diferido,
              # X registrado/agendado e a DECISAO do fechar.
              # fechar_geracao sobe a cada "Nao/Cancelar": continuacao
              # de fechar capturada antes fica invalida (o "Nao"
              # manda), a de gerar so comeca depois da decisao.
              "dialogos_diferidos": 0, "fechar_dialogo": False,
              "fechar_agendado": False, "fechar_geracao": 0,
              "continuacoes_pendentes": 0, "salvar_agendado": False}
    botoes = {}

    def _perguntar(chamada):
        """messagebox com guarda de corrida fechar x dialogo."""
        estado["dialogos"] += 1
        try:
            return chamada()
        finally:
            estado["dialogos"] -= 1

    # Fila de continuacoes do salvar (v1.8): gerar-depois e
    # fechar-depois so rodam com a janela ESTAVEL - sem dialogo
    # aberto, sem dialogo diferido esperando, sem X registrado/
    # agendado, sem dialogo de fechar em curso e sem operacao.
    _continuacoes = []
    _proc_cont = {"agendado": False}
    # v1.9: salvar pedido com dialogo (diferido) ainda aberto nao
    # some em silencio: a intencao fica agendada aqui e comeca
    # quando a janela estabilizar (fechar manda sobre gerar/direto).
    _salvar_agendado = {"intent": None}

    def _janela_viva():
        try:
            return bool(janela.winfo_exists())
        except Exception:
            return False

    def _sincronizar_continuacoes():
        estado["continuacoes_pendentes"] = len(_continuacoes)

    def _descartar_continuacoes():
        del _continuacoes[:]
        _sincronizar_continuacoes()

    def _agendar_continuacoes():
        if (_continuacoes and not _proc_cont["agendado"]
                and _janela_viva()):
            _proc_cont["agendado"] = True
            janela.after(50, _processar_continuacoes)

    def _processar_continuacoes():
        _proc_cont["agendado"] = False
        while _continuacoes:
            if not _janela_viva() or estado["fechar_pendente"]:
                # Fechamento confirmado/janela fora: continuacao
                # obsoleta, nunca roda sob dialogo nem apos fechar.
                _descartar_continuacoes()
                return
            if (estado["dialogos"] > 0
                    or estado["dialogos_diferidos"] > 0
                    or estado["fechar_dialogo"]
                    or estado["fechar_registrado"]
                    or estado["fechar_agendado"]
                    or estado["salvar_agendado"]
                    or estado["ocupado"]):
                _agendar_continuacoes()
                return
            item = _continuacoes.pop(0)
            _sincronizar_continuacoes()
            if (item["tipo"] == "fechar"
                    and item["geracao"] != estado["fechar_geracao"]):
                continue  # "Nao" depois do pedido: nao fecha
            item["callback"]()
        _sincronizar_continuacoes()

    def _enfileirar_continuacao(callback, tipo, geracao=None):
        # v1.9: a geracao e a capturada no INICIO do salvar, nao a
        # do fim - "Nao" respondido DURANTE o salvar (antes do fim)
        # sobe a geracao e o fechar-depois capturado antes morre.
        # Capturar aqui (no fim) nascia ja com a geracao nova e o
        # "Nao" era ignorado: janela destruia mesmo assim.
        if geracao is None:
            geracao = estado["fechar_geracao"]
        _continuacoes.append(
            {"callback": callback, "tipo": tipo, "geracao": geracao})
        _sincronizar_continuacoes()
        _agendar_continuacoes()

    def _invalidar_fechar_pendente():
        """'Nao/Cancelar' no fechar: fechar-depois antigo morre."""
        estado["fechar_geracao"] += 1
        _agendar_continuacoes()

    def _dialogo_fim_operacao(chamada):
        """Dialogo de fim (salvar) sem abrir por cima de outro.

        Se ja ha dialogo modal aberto (ex.: o de fechar, durante cujo
        laco aninhado o salvar terminou), NAO abre um segundo por
        cima: adia (dialogos_diferidos conta a espera, e a
        continuacao do salvar espera junto) e so mostra quando o
        dialogo aberto fechar - e desiste se o fechamento ja foi
        confirmado (fechar_pendente) ou a janela ja nao existe. O
        resultado ja esta no registro/status, entao desistir nao
        esconde nada."""
        if estado["fechar_pendente"]:
            return
        if estado["dialogos"] <= 0:
            _perguntar(chamada)
            _fechar_registrado()
            _agendar_continuacoes()
            return
        estado["dialogos_diferidos"] += 1

        def tentar_de_novo():
            if not _janela_viva() or estado["fechar_pendente"]:
                estado["dialogos_diferidos"] -= 1
                _agendar_continuacoes()
                return
            if estado["dialogos"] > 0:
                janela.after(100, tentar_de_novo)
                return
            estado["dialogos_diferidos"] -= 1
            _perguntar(chamada)
            _fechar_registrado()
            _agendar_continuacoes()

        janela.after(100, tentar_de_novo)

    def _fechar_registrado():
        """True se o X chegou durante o dialogo: nao segue a acao.

        Agenda o fechamento para logo apos o callback atual (a
        janela ainda existe; ao_fechar decide cancelar/salvar).
        fechar_agendado segura a continuacao ate a decisao."""
        if not estado["fechar_registrado"]:
            return False
        estado["fechar_registrado"] = False
        estado["fechar_agendado"] = True
        janela.after(0, ao_fechar)
        return True

    def _destruir_janela():
        _descartar_continuacoes()
        _salvar_agendado["intent"] = None
        estado["salvar_agendado"] = False
        if estado["servidor"] is not None:
            try:
                estado["servidor"].shutdown()
            except Exception:
                pass
            estado["servidor"] = None
        janela.destroy()

    def _fim_operacao():
        """Libera a janela apos gerar/resumo/salvar (thread da GUI)."""
        estado["ocupado"] = False
        estado["tipo_ocupado"] = None
        estado["cancelar"] = False
        barra["value"] = 0
        for nome_botao, b in botoes.items():
            b.config(state="disabled" if nome_botao == "cancelar"
                     else "normal")
        try:
            btn_salvar_prog.config(state="normal")
        except Exception:
            pass
        if estado["fechar_pendente"]:
            estado["fechar_pendente"] = False
            _destruir_janela()
            return True
        return False

    def escrever(texto):
        log.insert("end", _nome_seguro(texto) + "\n")
        log.see("end")

    # Progresso da GUI coalescido (v1.7): no maximo UM after pendente;
    # chamadas em rajada so trocam o valor guardado (sem flood de
    # callbacks atrasados atualizando a janela depois do fim).
    _prog_pendente = {"valor": None, "agendado": False}

    def progresso(feitos, total, nome):
        _prog_pendente["valor"] = (feitos, total, nome)
        if _prog_pendente["agendado"]:
            return
        _prog_pendente["agendado"] = True

        def atualizar():
            _prog_pendente["agendado"] = False
            valor = _prog_pendente["valor"]
            if valor is None or not estado["ocupado"]:
                return
            feitos, total, nome = valor
            barra["maximum"] = max(total, 1)
            barra["value"] = feitos
            status.config(text="Lendo %s/%d: %s"
                          % ("%g" % feitos, total, nome))
        janela.after(0, atualizar)

    def rodar(gerar):
        if estado["ocupado"]:
            return
        if (estado["dialogos"] > 0 or estado["dialogos_diferidos"] > 0
                or estado["fechar_dialogo"]
                or estado["fechar_registrado"]
                or estado["fechar_agendado"]):
            # Nunca inicia gerar/resumo durante o dialogo de fechar
            # nem com dialogo diferido esperando (v1.8): a
            # continuacao enfileirada chama de novo apos a decisao.
            # Clique direto nesse intervalo nao some em silencio.
            status.config(text="Aguarde o dialogo atual fechar e "
                               "clique de novo (nada foi iniciado).")
            return
        if gerar and prog_estado["sujo"]:
            resposta = _perguntar(lambda: messagebox.askyesnocancel(
                "Programacao nao salva",
                "Ha alteracoes na aba Programacao ainda nao salvas.\n\n"
                "Sim = salvar a programacao e gerar a grade\n"
                "Nao = gerar a grade sem salvar a programacao\n"
                "Cancelar = nao gerar"))
            if _fechar_registrado():
                return  # X durante o dialogo: nao inicia gerar/salvar
            if resposta is None:
                return
            if resposta:
                # Salvar roda fora da thread da GUI, com progresso;
                # so gera depois que o salvar terminar bem.
                if not salvar_programacao_gui(
                        continuacao=lambda ok: rodar(True) if ok
                        else None,
                        continuacao_tipo="gerar"):
                    status.config(
                        text="Salvar nao comecou (operacao em "
                             "andamento); gerar nao foi iniciado.")
                    escrever("AVISO: salvar nao comecou (operacao em "
                             "andamento); gerar nao foi iniciado.")
                return
        estado["ocupado"] = True
        estado["tipo_ocupado"] = "gerar" if gerar else "resumo"
        estado["cancelar"] = False
        estado["editou_durante"] = False
        for nome_botao, b in botoes.items():
            b.config(state="normal" if nome_botao == "cancelar"
                     else "disabled")
        # Salvar durante gerar/resumo: bloqueado. Editar continua
        # possivel, mas o resumo sai marcado como defasado.
        btn_salvar_prog.config(state="disabled")
        status.config(text=("Gerando grade.js... (Cancelar para "
                            "interromper)" if gerar else
                            "Lendo as pastas para o resumo..."))

        def trabalho():
            # Igual a CLI (v3.1.3): valida antes de gerar;
            # invalida recusa sem gravar e status nao e Pronto.
            try:
                resultado = _executar_grade_resumo(
                    base, gerar, progresso=progresso,
                    cancelar=lambda: estado["cancelar"])
                texto = resultado["texto"]
                texto_status = resultado["status"]
            except OperacaoCancelada as erro:
                texto_status = "Cancelado (nada gravado pela metade)."
                texto = "CANCELADO: " + str(erro)
            except Exception as erro:  # nunca falha em silencio
                texto_status = "Erro (ver registro)."
                texto = "ERRO: %r" % (erro,)
            def fim():
                if estado["editou_durante"]:
                    texto_final = texto + (
                        "\n\nAVISO: voce editou a programacao durante "
                        "esta operacao; o resumo acima pode estar "
                        "DEFASADO. Salve a programacao e rode o "
                        "Resumo/Gerar de novo para conferir.")
                else:
                    texto_final = texto
                escrever(texto_final)
                escrever("-" * 56)
                status.config(text=texto_status)
                _fim_operacao()
            janela.after(0, fim)

        threading.Thread(target=trabalho, daemon=True).start()

    def cancelar_operacao():
        if estado["ocupado"]:
            estado["cancelar"] = True
            status.config(text="Cancelando... (termina o arquivo/"
                               "passo atual; nada fica pela metade)")

    def previa():
        import webbrowser
        if estado["servidor"] is None:
            if prog_estado["sujo"]:
                escrever("AVISO: a previa usa a programacao.js SALVA; "
                         "salve na aba Programacao para ver as mudancas.")
            servidor = criar_servidor_previa(base)
            estado["servidor"] = servidor
            threading.Thread(target=servidor.serve_forever, daemon=True).start()
            url = "http://127.0.0.1:%d/" % servidor.server_address[1]
            botoes["previa"].config(text="Parar previa local")
            status.config(text="Previa local em " + url)
            escrever("Previa local: " + url + " (so neste PC)")
            webbrowser.open(url)
        else:
            estado["servidor"].shutdown()
            estado["servidor"] = None
            botoes["previa"].config(text="Previa local (127.0.0.1)")
            status.config(text="Previa parada.")

    def abrir_pasta():
        try:
            if sys.platform.startswith("win"):
                os.startfile(str(base))  # noqa: S606 - pasta do proprio usuario
            elif sys.platform == "darwin":
                subprocess.Popen(["open", str(base)])
            else:
                subprocess.Popen(["xdg-open", str(base)])
        except OSError as erro:
            _perguntar(lambda: messagebox.showerror(
                "Abrir pasta", str(erro)))
            _fechar_registrado()

    linha = tk.Frame(aba_grade)
    linha.pack(fill="x", padx=12, pady=(0, 12))
    botoes["gerar"] = tk.Button(linha, text="Gerar grade.js",
                                command=lambda: rodar(True))
    botoes["resumo"] = tk.Button(linha, text="Resumo (nao grava)",
                                 command=lambda: rodar(False))
    botoes["previa"] = tk.Button(linha, text="Previa local (127.0.0.1)",
                                 command=previa)
    botoes["pasta"] = tk.Button(linha, text="Abrir pasta",
                                command=abrir_pasta)
    botoes["cancelar"] = tk.Button(linha, text="Cancelar",
                                   command=cancelar_operacao,
                                   state="disabled")
    for b in botoes.values():
        b.pack(side="left", expand=True, fill="x", padx=4, ipady=6)

    # ------------------------------------------------ abas do config
    # Radio/aparencia + Grade automatica (v3.2.0): editar tudo
    # do config.js sem gravar sozinho; SALVAR CONFIGURACAO
    # grande sempre visivel no topo das duas abas, com backup,
    # Recarregar, Restaurar padrao, indicador de nao-salvo e
    # previa da linha do dia pelo motor (node) antes de salvar.
    cfg_carregado, cfg_erro, cfg_existe = \
        carregar_config_editor(base)
    # Campo com tipo/valor errado no config.js (v3.2.1):
    # GUI abre nomeando cada um na tela (indicador das
    # duas abas + registro), sem converter em silencio.
    # v3.2.2 uniforme p/ TODAS as classes (invalido, aviso
    # de fuso, __proto__/surrogate preservado, config
    # ilegivel): ou SALVAR bloqueia nomeando o campo que
    # ainda esta invalido na tela, ou pede confirmacao
    # listando campo: arquivo/digitado -> gravado/vale
    # antes de gravar (original fica no backup).
    cfg_invalidos_iniciais, cfg_avisos_iniciais = \
        validar_config_editor(cfg_carregado)
    cfg_estado = {"config": copy.deepcopy(cfg_carregado),
                  "original": copy.deepcopy(cfg_carregado),
                  "sujo": False, "carregando": True,
                  "logo_origem": None, "erro": cfg_erro,
                  "invalidos": list(cfg_invalidos_iniciais),
                  "avisos": list(cfg_avisos_iniciais),
                  "sel_bloco": 0, "sel_insercao": 0,
                  "sel_rede": None}
    cfg_vars = {}
    cfg_checks = {}
    cfg_rotulos_pendencia = []
    cfg_botoes_salvar = []

    def cfg_texto_invalidos():
        invalidos = cfg_estado.get("invalidos") or []
        avisos_cfg = cfg_estado.get("avisos") or []
        erro_cfg = cfg_estado.get("erro")
        if not invalidos and not avisos_cfg and not erro_cfg:
            return ""
        partes = []
        if erro_cfg:
            partes.append("⚠ " + erro_cfg)
        if invalidos:
            partes.append(
                "⚠ Campo(s) com tipo/valor invalido no "
                "config.js: " + "; ".join(invalidos[:6])
                + ("; e mais %d" % (len(invalidos) - 6)
                   if len(invalidos) > 6 else ""))
        if avisos_cfg:
            partes.append(
                "⚠ Aviso(s): " + "; ".join(avisos_cfg[:3]))
        return (" ".join(partes)
                + ". Corrija na tela o que SALVAR bloquear "
                  "nomeando; campo substituido na tela ou "
                  "com aviso so grava apos confirmacao "
                  "campo a campo (arquivo/digitado -> "
                  "gravado/vale; original fica no backup).")

    def cfg_marcar_sujo(*_args):
        if cfg_estado["carregando"]:
            return
        cfg_estado["sujo"] = True
        texto_invalido = cfg_texto_invalidos()
        for rotulo in cfg_rotulos_pendencia:
            rotulo.config(
                text="● Configuracao NAO salva - clique em "
                     "SALVAR CONFIGURACAO (editar nao grava "
                     "sozinho)."
                     + (" " + texto_invalido
                        if texto_invalido else ""),
                fg="#b00020")

    def cfg_limpar_sujo(texto):
        cfg_estado["sujo"] = False
        texto_invalido = cfg_texto_invalidos()
        for rotulo in cfg_rotulos_pendencia:
            if texto_invalido:
                rotulo.config(
                    text=texto_invalido, fg="#b00020")
            else:
                rotulo.config(text=texto, fg="#555555")

    def cfg_var(campo, valor=""):
        var = tk.StringVar(value=str(valor))
        var.trace_add("write", cfg_marcar_sujo)
        cfg_vars[campo] = var
        return var

    def cfg_check(campo, texto, pai):
        var = tk.BooleanVar(value=False)
        var.trace_add("write", cfg_marcar_sujo)
        cfg_checks[campo] = var
        return tk.Checkbutton(pai, text=texto, variable=var,
                              anchor="w")

    def cfg_aba_rolavel(aba, texto_intro):
        """Barra fixa (salvar sempre visivel) + corpo rolavel."""
        barra_cfg = tk.Frame(aba)
        barra_cfg.pack(fill="x", padx=10, pady=(8, 2))
        btn_salvar = tk.Button(
            barra_cfg, text="SALVAR CONFIGURACAO",
            font=("TkDefaultFont", 11, "bold"))
        btn_salvar.pack(side="left", expand=True, fill="x",
                        padx=2, ipady=6)
        cfg_botoes_salvar.append(btn_salvar)
        btn_recarregar_cfg = tk.Button(
            barra_cfg, text="Recarregar")
        btn_recarregar_cfg.pack(side="left", padx=2, ipady=6)
        btn_padrao_cfg = tk.Button(
            barra_cfg, text="Restaurar padrao")
        btn_padrao_cfg.pack(side="left", padx=2, ipady=6)
        rotulo_pend = rotulo_quebravel(aba, "", fg="#555555")
        rotulo_pend.pack(fill="x", padx=10)
        cfg_rotulos_pendencia.append(rotulo_pend)
        rotulo_quebravel(aba, texto_intro, fg="#555555").pack(
            fill="x", padx=10, pady=(2, 4))
        corpo_cfg = tk.Frame(aba)
        corpo_cfg.pack(fill="both", expand=True, padx=10,
                       pady=4)
        corpo_cfg.columnconfigure(0, weight=1)
        corpo_cfg.rowconfigure(0, weight=1)
        canvas_cfg = tk.Canvas(corpo_cfg, highlightthickness=0)
        rolagem_cfg = ttk.Scrollbar(
            corpo_cfg, orient="vertical",
            command=canvas_cfg.yview)
        quadro_cfg = tk.Frame(canvas_cfg)
        janela_cfg = canvas_cfg.create_window(
            (0, 0), window=quadro_cfg, anchor="nw")

        def _ajustar_cfg(_evento=None):
            canvas_cfg.configure(
                scrollregion=canvas_cfg.bbox("all"))
            largura = max(canvas_cfg.winfo_width(),
                          quadro_cfg.winfo_reqwidth())
            canvas_cfg.itemconfigure(janela_cfg, width=largura)
        quadro_cfg.bind("<Configure>", _ajustar_cfg)
        canvas_cfg.bind("<Configure>", _ajustar_cfg)
        canvas_cfg.configure(yscrollcommand=rolagem_cfg.set)
        canvas_cfg.grid(row=0, column=0, sticky="nsew")
        rolagem_cfg.grid(row=0, column=1, sticky="ns")
        return (quadro_cfg, btn_salvar, btn_recarregar_cfg,
                btn_padrao_cfg, canvas_cfg)

    def cfg_secao(pai, titulo):
        secao = tk.LabelFrame(pai, text=titulo)
        secao.pack(fill="x", pady=6)
        secao.columnconfigure(1, weight=1)
        return secao

    def cfg_linha(secao, linha, rotulo, widget, esticar=True):
        tk.Label(secao, text=rotulo, anchor="w").grid(
            row=linha, column=0, sticky="w", padx=6, pady=3)
        widget.grid(row=linha, column=1,
                    sticky="ew" if esticar else "w",
                    padx=6, pady=3)
        return widget

    def cfg_entrada(secao, linha, rotulo, campo, largura=34):
        return cfg_linha(
            secao, linha, rotulo,
            tk.Entry(secao, textvariable=cfg_var(campo),
                     width=largura))

    def cfg_spin(secao, linha, rotulo, campo, minimo, maximo,
                 incremento=1):
        return cfg_linha(
            secao, linha, rotulo,
            tk.Spinbox(secao, from_=minimo, to=maximo,
                       increment=incremento,
                       textvariable=cfg_var(campo), width=12),
            esticar=False)

    def cfg_combo(secao, linha, rotulo, campo, valores,
                  largura=34):
        return cfg_linha(
            secao, linha, rotulo,
            ttk.Combobox(secao, textvariable=cfg_var(campo),
                         values=valores, width=largura),
            esticar=False)

    # ----- aba Radio/aparencia -----
    (quadro_radio, btn_salvar_radio, btn_recarregar_radio,
     btn_padrao_radio, canvas_radio) = cfg_aba_rolavel(
        aba_radio,
        "Nome/slogan/logo/manifest/titulo num lugar so: "
        "SALVAR CONFIGURACAO sincroniza config.js + "
        "manifest.webmanifest (name/short_name/tema) + "
        "<title> do index.html e copia a logo escolhida "
        "para logo/logo.png, tudo com backup.")
    secao_ident = cfg_secao(quadro_radio, "Identidade")
    cfg_entrada(secao_ident, 0, "Nome da radio:", "nome")
    cfg_entrada(secao_ident, 1, "Slogan:", "slogan")
    cfg_linha(secao_ident, 2, "Mostrar nome/slogan:",
              cfg_check("mostrarNomeSlogan",
                        "mostrar texto na tela (nome/slogan "
                        "ja vao na logo)", secao_ident))
    linha_logo = tk.Frame(secao_ident)
    var_logo = tk.StringVar(value="logo/logo.png (atual)")
    tk.Label(linha_logo, textvariable=var_logo,
             anchor="w").pack(side="left", fill="x",
                              expand=True)
    btn_logo = tk.Button(linha_logo, text="Escolher logo PNG...")
    btn_logo.pack(side="right", padx=4, ipady=3)
    cfg_linha(secao_ident, 3, "Logo:", linha_logo)
    secao_cores = cfg_secao(
        quadro_radio, "Cores (so aqui; sem paleta no app)")
    vars_cores = {}
    for i_cor, campo_cor in enumerate(
            ("fundo", "fundoCartao", "texto", "textoSuave",
             "destaque", "destaqueTexto", "borda")):
        var_cor = cfg_var("cores." + campo_cor)
        vars_cores[campo_cor] = var_cor
        linha_cor = tk.Frame(secao_cores)
        tk.Entry(linha_cor, textvariable=var_cor,
                 width=12).pack(side="left")
        amostra = tk.Label(linha_cor, text="  ", width=4,
                           relief="sunken")
        amostra.pack(side="left", padx=6)

        def _amostra(var=var_cor, rotulo=amostra):
            valor = var.get().strip()
            if re.fullmatch(r"#[0-9a-fA-F]{6}", valor):
                rotulo.config(bg=valor)
        var_cor.trace_add("write", lambda *_a, f=_amostra: f())
        btn_cor = tk.Button(linha_cor, text="Escolher cor")

        def _escolher_cor(var=var_cor):
            from tkinter import colorchooser
            _rgb, hex_cor = colorchooser.askcolor(
                color=var.get() or None, parent=janela,
                title="Escolher cor")
            if hex_cor:
                var.set(hex_cor.lower())
        btn_cor.config(command=_escolher_cor)
        btn_cor.pack(side="left", ipady=2)
        cfg_linha(secao_cores, i_cor, campo_cor + ":",
                  linha_cor)
    secao_geral = cfg_secao(quadro_radio, "Geral")
    fusos_lista = sorted(set(_FUSOS_INTL.values()))
    cfg_combo(secao_geral, 0, "Fuso da radio (IANA):",
              "fusoRadio", fusos_lista)
    cfg_linha(secao_geral, 1, "Autoplay:",
              cfg_check("autoplay",
                        "tocar ao abrir (padrao desligado; "
                        "ouvinte pode ligar no app)",
                        secao_geral))
    cfg_spin(secao_geral, 2, "Volume padrao (0 a 1):",
             "volumePadrao", 0, 1, 0.05)
    cfg_spin(secao_geral, 3, "Segundos por slide:",
             "slidesSegundos", 1, 3600)
    secao_redes = cfg_secao(
        quadro_radio,
        "Redes (livres: adicione/remova nome + link; "
        "vazio nao aparece)")
    lista_redes = tk.Listbox(secao_redes, height=6,
                             exportselection=False)
    lista_redes.grid(row=0, column=0, columnspan=2,
                     sticky="ew", padx=6, pady=4)
    var_rede_nome = cfg_var("rede_nome")
    var_rede_link = cfg_var("rede_link")
    cfg_linha(secao_redes, 1, "Nome da rede:",
              tk.Entry(secao_redes,
                       textvariable=var_rede_nome, width=24))
    cfg_linha(secao_redes, 2, "Link completo:",
              tk.Entry(secao_redes,
                       textvariable=var_rede_link, width=44))
    linha_redes_btn = tk.Frame(secao_redes)
    linha_redes_btn.grid(row=3, column=0, columnspan=2,
                         sticky="ew", padx=6, pady=4)
    btn_rede_add = tk.Button(linha_redes_btn,
                             text="+ Adicionar/atualizar rede")
    btn_rede_rem = tk.Button(linha_redes_btn,
                             text="Remover rede")
    for b_rede in (btn_rede_add, btn_rede_rem):
        b_rede.pack(side="left", expand=True, fill="x",
                    padx=2, ipady=4)

    # ----- aba Grade automatica -----
    (quadro_auto, btn_salvar_auto, btn_recarregar_auto,
     btn_padrao_auto, canvas_auto) = cfg_aba_rolavel(
        aba_grade_auto,
        "Grade automatica entre eventos: blocos, vinheta, "
        "comerciais, sinal, hora certa, insercoes, "
        "repeticao minima e pastas novas. Previa da linha "
        "do dia pelo motor antes de salvar.")
    secao_vinheta = cfg_secao(quadro_auto, "Vinheta")
    cfg_spin(secao_vinheta, 0, "Vinheta a cada N musicas "
             "(0 desliga):", "vinhetaACada", 0, 999)
    combo_vinheta_pasta = cfg_combo(
        secao_vinheta, 1,
        "Pasta da vinheta (vazio = rotacao padrao):",
        "vinhetaPasta",
        ["", "vinhetas/padrao", "vinhetas"]
        + detectar_pastas(base))
    cfg_spin(secao_vinheta, 2, "Espacamento insercao/"
             "vinheta (musicas):",
             "espacamentoInsercaoVinhetaMusicas", 0, 999)
    cfg_linha(secao_vinheta, 3, "Pastas novas:",
              cfg_check("pastasNovasNaRotacao",
                        "pasta nova entra na rotacao "
                        "automatica", secao_vinheta))
    secao_comerciais = cfg_secao(quadro_auto, "Comerciais")
    cfg_linha(secao_comerciais, 0, "Comerciais:",
              cfg_check("comerciais",
                        "ligados (desmarcado desliga no "
                        "geral, em todos os blocos)",
                        secao_comerciais))
    cfg_entrada(secao_comerciais, 1,
                "Marcas (minutos, ex.: 0,15,30,45):",
                "comerciaisMinutos")
    cfg_spin(secao_comerciais, 2, "Comerciais por marca:",
             "comerciaisPorIntervalo", 1, 99)
    cfg_combo(secao_comerciais, 3, "Modo:",
              "comerciaisModo", ["aguardar", "cortar"])
    cfg_spin(secao_comerciais, 4, "Janela (segundos):",
             "janelaComercialSegundos", 0, 86400, 30)
    secao_sinal = cfg_secao(quadro_auto, "Sinal")
    cfg_linha(secao_sinal, 0, "Sinal:",
              cfg_check("sinal", "ligado", secao_sinal))
    cfg_entrada(secao_sinal, 1, "Minutos (ex.: 0):",
                "sinalMinutos")
    cfg_spin(secao_sinal, 2, "Quantidade:",
             "sinalQuantidade", 0, 99)
    cfg_combo(secao_sinal, 3, "Modo:", "sinalModo",
              ["aguardar", "cortar"])
    cfg_spin(secao_sinal, 4, "Janela (segundos):",
             "sinalJanelaSegundos", 0, 86400, 30)
    secao_hora = cfg_secao(quadro_auto, "Hora certa")
    cfg_linha(secao_hora, 0, "Hora certa:",
              cfg_check("horaCerta", "ligada", secao_hora))
    cfg_entrada(secao_hora, 1, "Minutos (ex.: 0):",
                "horaCertaMinutos")
    cfg_spin(secao_hora, 2, "Quantidade:",
             "horaCertaQuantidade", 0, 99)
    cfg_combo(secao_hora, 3, "Modo:", "horaCertaModo",
              ["aguardar", "cortar"])
    cfg_spin(secao_hora, 4, "Janela (segundos):",
             "horaCertaJanelaSegundos", 0, 86400, 30)
    cfg_combo(secao_hora, 5, "Ordem sinal/hora:",
              "sinalHoraOrdem",
              ["sinal-hora", "hora-sinal"])
    cfg_spin(secao_hora, 6, "Supressao sinal/hora (min):",
             "supressaoSinalHoraMinutos", 0, 1440)
    secao_rep = cfg_secao(quadro_auto, "Repeticao minima")
    cfg_spin(secao_rep, 0, "Mesma musica (min, 0 desliga):",
             "repeticaoMinimaMusicaMinutos", 0, 10080, 5)
    cfg_spin(secao_rep, 1, "Mesmo artista (min, 0 desliga):",
             "repeticaoMinimaArtistaMinutos", 0, 10080, 5)
    secao_blocos = cfg_secao(
        quadro_auto,
        "Blocos por horario/dia (sobrescrita por bloco no "
        "campo extra, ex.: vinhetaACada=5, comerciais=false)")
    lista_blocos = tk.Listbox(secao_blocos, height=6,
                              exportselection=False)
    lista_blocos.grid(row=0, column=0, columnspan=2,
                      sticky="ew", padx=6, pady=4)
    linha_blocos_btn = tk.Frame(secao_blocos)
    linha_blocos_btn.grid(row=1, column=0, columnspan=2,
                          sticky="ew", padx=6, pady=2)
    btn_bloco_novo = tk.Button(linha_blocos_btn, text="+ Novo")
    btn_bloco_dup = tk.Button(linha_blocos_btn,
                              text="Duplicar")
    btn_bloco_rem = tk.Button(linha_blocos_btn,
                              text="Remover")
    btn_bloco_aplicar = tk.Button(
        linha_blocos_btn, text="Aplicar no bloco")
    for b_bloco in (btn_bloco_novo, btn_bloco_dup,
                    btn_bloco_rem, btn_bloco_aplicar):
        b_bloco.pack(side="left", expand=True, fill="x",
                     padx=2, ipady=4)
    for i_bloco, (rotulo_bloco, campo_bloco) in enumerate((
            ("Nome:", "bloco_nome"), ("Inicio HH:MM:",
             "bloco_inicio"), ("Fim HH:MM:", "bloco_fim"),
            ("Pasta:", "bloco_pasta"),
            ("Sobrescritas (campo=valor, ...):",
             "bloco_extra"))):
        cfg_entrada(secao_blocos, 2 + i_bloco, rotulo_bloco,
                    campo_bloco, largura=40)
    linha_bloco_dias = tk.Frame(secao_blocos)
    linha_bloco_dias.grid(row=7, column=0, columnspan=2,
                          sticky="ew", padx=6, pady=4)
    tk.Label(linha_bloco_dias, text="Dias:").pack(side="left")
    vars_bloco_dias = []
    for nome_dia in DIAS_NOMES:
        var_dia = tk.BooleanVar(value=True)
        var_dia.trace_add("write", cfg_marcar_sujo)
        vars_bloco_dias.append(var_dia)
        tk.Checkbutton(linha_bloco_dias, text=nome_dia,
                       variable=var_dia).pack(side="left")
    secao_ins = cfg_secao(
        quadro_auto, "Insercoes automaticas por pasta")
    lista_insercoes = tk.Listbox(secao_ins, height=5,
                                 exportselection=False)
    lista_insercoes.grid(row=0, column=0, columnspan=2,
                         sticky="ew", padx=6, pady=4)
    linha_ins_btn = tk.Frame(secao_ins)
    linha_ins_btn.grid(row=1, column=0, columnspan=2,
                       sticky="ew", padx=6, pady=2)
    btn_ins_nova = tk.Button(linha_ins_btn, text="+ Nova")
    btn_ins_dup = tk.Button(linha_ins_btn, text="Duplicar")
    btn_ins_rem = tk.Button(linha_ins_btn, text="Remover")
    btn_ins_aplicar = tk.Button(linha_ins_btn,
                                text="Aplicar na insercao")
    for b_ins in (btn_ins_nova, btn_ins_dup, btn_ins_rem,
                  btn_ins_aplicar):
        b_ins.pack(side="left", expand=True, fill="x",
                   padx=2, ipady=4)
    combo_ins_pasta = cfg_combo(
        secao_ins, 2, "Pasta:", "insercao_pasta",
        detectar_pastas(base), largura=40)
    cfg_spin(secao_ins, 3, "A cada N musicas:",
             "insercao_a_cada", 1, 9999)
    secao_previa = cfg_secao(
        quadro_auto, "Previa da linha do dia (antes de salvar)")
    btn_previa_dia = tk.Button(
        secao_previa,
        text="Previa da linha do dia (motor, sem gravar)")
    btn_previa_dia.grid(row=0, column=0, columnspan=2,
                        sticky="ew", padx=6, pady=4, ipady=5)
    texto_previa = scrolledtext.ScrolledText(
        secao_previa, height=10, width=70, wrap="word")
    texto_previa.grid(row=1, column=0, columnspan=2,
                      sticky="ew", padx=6, pady=4)

    # ----- estado <-> tela do config -----
    def cfg_fmt_numero(valor):
        if isinstance(valor, bool) or not isinstance(
                valor, (int, float)) or valor != valor or \
                valor in (float("inf"), float("-inf")):
            return str(valor)
        if isinstance(valor, float) and valor == int(valor) \
                and abs(valor) < 1e15:
            return str(int(valor))
        return str(valor)

    def cfg_carregar_tela():
        cfg_estado["carregando"] = True
        try:
            config = cfg_estado["config"]
            padroes_tela = config_padrao_v320()

            def texto_tela(campo):
                valor = config.get(campo)
                return valor if isinstance(valor, str) \
                    else str(padroes_tela[campo])

            def numero_tela(campo):
                valor = config.get(campo)
                if isinstance(valor, bool) or not isinstance(
                        valor, (int, float)) or \
                        valor != valor or valor in (
                            float("inf"), float("-inf")):
                    return cfg_fmt_numero(padroes_tela[campo])
                return cfg_fmt_numero(valor)
            for campo in ("nome", "slogan", "fusoRadio",
                          "vinhetaPasta", "comerciaisModo",
                          "sinalModo", "horaCertaModo",
                          "sinalHoraOrdem"):
                cfg_vars[campo].set(texto_tela(campo))
            for campo in ("volumePadrao", "slidesSegundos",
                          "vinhetaACada",
                          "comerciaisPorIntervalo",
                          "janelaComercialSegundos",
                          "sinalQuantidade",
                          "sinalJanelaSegundos",
                          "horaCertaQuantidade",
                          "horaCertaJanelaSegundos",
                          "supressaoSinalHoraMinutos",
                          "espacamentoInsercaoVinhetaMusicas",
                          "repeticaoMinimaMusicaMinutos",
                          "repeticaoMinimaArtistaMinutos"):
                cfg_vars[campo].set(numero_tela(campo))
            for campo in _CAMPOS_MINUTOS_V320:
                valor_min = config.get(campo)
                if isinstance(valor_min, list):
                    # Item invalido aparece como texto p/
                    # corrigir (quinze/15.9/true), nunca
                    # truncado/convertido em silencio.
                    cfg_vars[campo].set(",".join(
                        "true" if item is True else
                        "false" if item is False else
                        cfg_fmt_numero(item)
                        if isinstance(item, (int, float))
                        else str(item)
                        for item in valor_min))
                elif isinstance(valor_min, str):
                    cfg_vars[campo].set(valor_min)
                else:
                    cfg_vars[campo].set("")
            for campo, var_check in cfg_checks.items():
                valor_check = config.get(campo)
                # "false" em texto NAO inverte nem liga:
                # tipo errado mostra o padrao e o campo
                # esta nomeado no indicador (v3.2.1).
                var_check.set(
                    valor_check if isinstance(
                        valor_check, bool)
                    else bool(padroes_tela[campo]))
            cores = config.get("cores")
            if not isinstance(cores, dict):
                cores = {}
            for campo_cor, var_cor in vars_cores.items():
                valor_cor = cores.get(campo_cor)
                var_cor.set(
                    valor_cor if isinstance(valor_cor, str)
                    else padroes_tela["cores"][campo_cor])
            var_logo.set(
                cfg_estado["logo_origem"]
                or "logo/logo.png (atual)")
            # Rede digitada nao atravessa recarregar/
            # restaurar: campos limpos a cada carga.
            var_rede_nome.set("")
            var_rede_link.set("")
            cfg_atualizar_redes()
            cfg_atualizar_blocos()
            cfg_atualizar_insercoes()
        finally:
            cfg_estado["carregando"] = False

    def cfg_atualizar_redes():
        redes = cfg_estado["config"].get("redes")
        if not isinstance(redes, dict):
            redes = {}
        lista_redes.delete(0, "end")
        for nome_rede in redes:
            link_rede = redes[nome_rede]
            lista_redes.insert(
                "end", "%s = %s" % (
                    nome_rede,
                    link_rede if isinstance(link_rede, str)
                    and link_rede else
                    "(vazio)" if link_rede == "" else
                    _repr_curto(link_rede)))

    def cfg_atualizar_blocos():
        blocos = cfg_estado["config"].get("blocos")
        if not isinstance(blocos, list):
            blocos = []
        lista_blocos.delete(0, "end")
        for bloco in blocos:
            if isinstance(bloco, dict):
                dias_bloco = bloco.get("dias")
                desconhecidos_bloco = [
                    c for c in bloco if c not in (
                        "nome", "inicio", "fim", "dias",
                        "pasta") and c not in (
                        "vinhetaACada", "vinhetaPasta",
                        "espacamentoInsercaoVinhetaMusicas",
                        "comerciais", "comerciaisMinutos",
                        "comerciaisPorIntervalo",
                        "comerciaisModo",
                        "janelaComercialSegundos", "sinal",
                        "sinalMinutos", "sinalQuantidade",
                        "sinalModo", "sinalJanelaSegundos",
                        "horaCerta", "horaCertaMinutos",
                        "horaCertaQuantidade", "horaCertaModo",
                        "horaCertaJanelaSegundos",
                        "sinalHoraOrdem",
                        "supressaoSinalHoraMinutos",
                        "repeticaoMinimaMusicaMinutos",
                        "repeticaoMinimaArtistaMinutos",
                        "pastasNovasNaRotacao")]
                lista_blocos.insert(
                    "end", "%s %s-%s dias %s pasta %s%s" % (
                        bloco.get("nome"), bloco.get("inicio"),
                        bloco.get("fim"),
                        ",".join(str(d) for d in dias_bloco)
                        if isinstance(dias_bloco, list)
                        else _repr_curto(dias_bloco),
                        bloco.get("pasta"),
                        " (+%d campo(s) desconhecido(s) "
                        "preservado(s): %s)"
                        % (len(desconhecidos_bloco),
                           ", ".join(desconhecidos_bloco))
                        if desconhecidos_bloco else ""))
            else:
                lista_blocos.insert(
                    "end", "bloco invalido (%s) - remova "
                           "para salvar"
                    % _repr_curto(bloco))
        if blocos:
            sel = max(0, min(cfg_estado["sel_bloco"],
                             len(blocos) - 1))
            cfg_estado["sel_bloco"] = sel
            lista_blocos.selection_set(sel)
            cfg_carregar_bloco()

    def cfg_carregar_bloco():
        blocos = cfg_estado["config"].get("blocos")
        if not isinstance(blocos, list) or not blocos:
            return
        bloco = blocos[cfg_estado["sel_bloco"]]
        era_carregando = cfg_estado["carregando"]
        cfg_estado["carregando"] = True
        try:
            if not isinstance(bloco, dict):
                for campo_bloco in ("bloco_nome",
                                    "bloco_inicio",
                                    "bloco_fim",
                                    "bloco_pasta",
                                    "bloco_extra"):
                    cfg_vars[campo_bloco].set("")
                for var_dia in vars_bloco_dias:
                    var_dia.set(False)
                return
            for campo_bloco, chave_bloco in (
                    ("bloco_nome", "nome"),
                    ("bloco_inicio", "inicio"),
                    ("bloco_fim", "fim"),
                    ("bloco_pasta", "pasta")):
                valor_bloco = bloco.get(chave_bloco, "")
                cfg_vars[campo_bloco].set(
                    valor_bloco if isinstance(
                        valor_bloco, str)
                    else _repr_curto(valor_bloco))
            # So sobrescrita CONHECIDA vai p/ o campo
            # extra; desconhecida fica no bloco, preservada
            # sem travar aplicar/salvar (v3.2.1).
            conhecidos_extra = {
                "vinhetaACada", "vinhetaPasta",
                "espacamentoInsercaoVinhetaMusicas",
                "comerciais", "comerciaisMinutos",
                "comerciaisPorIntervalo", "comerciaisModo",
                "janelaComercialSegundos", "sinal",
                "sinalMinutos", "sinalQuantidade",
                "sinalModo", "sinalJanelaSegundos",
                "horaCerta", "horaCertaMinutos",
                "horaCertaQuantidade", "horaCertaModo",
                "horaCertaJanelaSegundos", "sinalHoraOrdem",
                "supressaoSinalHoraMinutos",
                "repeticaoMinimaMusicaMinutos",
                "repeticaoMinimaArtistaMinutos",
                "pastasNovasNaRotacao"}
            extras = []
            for campo in sorted(bloco):
                if campo not in conhecidos_extra:
                    continue
                valor_extra = bloco[campo]
                if isinstance(valor_extra, bool):
                    extras.append("%s=%s" % (
                        campo,
                        "true" if valor_extra else "false"))
                elif isinstance(valor_extra, list):
                    extras.append("%s=%s" % (
                        campo, ",".join(
                            "true" if v is True else
                            "false" if v is False else
                            cfg_fmt_numero(v)
                            if isinstance(v, (int, float))
                            else str(v)
                            for v in valor_extra)))
                elif isinstance(valor_extra, str):
                    extras.append("%s=%s" % (campo,
                                             valor_extra))
                elif isinstance(valor_extra, (int, float)):
                    extras.append("%s=%s" % (
                        campo, cfg_fmt_numero(valor_extra)))
                else:
                    extras.append("%s=%s" % (
                        campo, _repr_curto(valor_extra)))
            cfg_vars["bloco_extra"].set("; ".join(extras))
            dias_bloco = bloco.get("dias")
            dias_validos = set()
            if isinstance(dias_bloco, list):
                for dia_bloco in dias_bloco:
                    if isinstance(dia_bloco, (int, float)) \
                            and not isinstance(
                                dia_bloco, bool) \
                            and dia_bloco == dia_bloco \
                            and dia_bloco not in (
                                float("inf"), float("-inf")) \
                            and int(dia_bloco) == dia_bloco \
                            and 0 <= dia_bloco <= 6:
                        dias_validos.add(int(dia_bloco))
            for i_dia, var_dia in enumerate(vars_bloco_dias):
                var_dia.set(i_dia in dias_validos)
        finally:
            cfg_estado["carregando"] = era_carregando

    def cfg_aplicar_bloco():
        blocos = cfg_estado["config"].get("blocos")
        if not isinstance(blocos, list):
            raise ValueError(
                "config.blocos: esperado lista de blocos, "
                "veio %s (clique em + Novo para comecar "
                "uma lista valida; o original esta nomeado "
                "no indicador)" % _repr_curto(blocos))
        if not blocos:
            return
        bloco = blocos[cfg_estado["sel_bloco"]]
        if not isinstance(bloco, dict):
            raise ValueError(
                "config.blocos[%d]: esperado objeto do "
                "bloco, veio %s (remova o bloco invalido "
                "para salvar)"
                % (cfg_estado["sel_bloco"],
                   _repr_curto(bloco)))
        bloco["nome"] = cfg_vars["bloco_nome"].get().strip()
        bloco["inicio"] = \
            cfg_vars["bloco_inicio"].get().strip()
        bloco["fim"] = cfg_vars["bloco_fim"].get().strip()
        bloco["pasta"] = cfg_vars["bloco_pasta"].get().strip()
        bloco["dias"] = [i for i, var_dia in
                         enumerate(vars_bloco_dias)
                         if var_dia.get()]
        # Sobrescritas: campo=valor; ... (true/false, numero,
        # lista de minutos separada por virgula, ou texto).
        conhecidos_extra = {
            "vinhetaACada", "vinhetaPasta",
            "espacamentoInsercaoVinhetaMusicas", "comerciais",
            "comerciaisMinutos", "comerciaisPorIntervalo",
            "comerciaisModo", "janelaComercialSegundos",
            "sinal", "sinalMinutos", "sinalQuantidade",
            "sinalModo", "sinalJanelaSegundos", "horaCerta",
            "horaCertaMinutos", "horaCertaQuantidade",
            "horaCertaModo", "horaCertaJanelaSegundos",
            "sinalHoraOrdem", "supressaoSinalHoraMinutos",
            "repeticaoMinimaMusicaMinutos",
            "repeticaoMinimaArtistaMinutos",
            "pastasNovasNaRotacao"}
        for campo in list(bloco):
            if campo in conhecidos_extra:
                del bloco[campo]
        texto_extra = cfg_vars["bloco_extra"].get().strip()
        if texto_extra:
            for parte in texto_extra.split(";"):
                if "=" not in parte:
                    raise ValueError(
                        "config.blocos[%d] sobrescrita sem "
                        "'=': %s (use campo=valor; campo=valor)"
                        % (cfg_estado["sel_bloco"],
                           parte.strip()))
                campo, valor = parte.split("=", 1)
                campo = campo.strip()
                valor = valor.strip()
                if campo not in conhecidos_extra:
                    raise ValueError(
                        "config.blocos[%d].%s: sobrescrita "
                        "desconhecida (vale campo do config, "
                        "ex.: vinhetaACada, comerciais, "
                        "horaCerta)"
                        % (cfg_estado["sel_bloco"], campo))
                if campo in _CAMPOS_BOOL_V320:
                    # So true/false vira booleano; outro
                    # texto fica texto e a validacao nomeia
                    # o campo (nunca inverte em silencio).
                    bloco[campo] = (
                        valor.lower() == "true"
                        if valor.lower() in ("true", "false")
                        else valor)
                elif campo in _CAMPOS_MINUTOS_V320:
                    bloco[campo] = cfg_parse_minutos(
                        campo, valor)
                elif campo in _CAMPOS_NUM_V320:
                    bloco[campo] = cfg_parse_numero(
                        "blocos[%d].%s"
                        % (cfg_estado["sel_bloco"], campo),
                        valor,
                        inteiro=_CAMPOS_NUM_V320[campo][2])
                else:
                    bloco[campo] = valor
        cfg_marcar_sujo()
        cfg_atualizar_blocos()

    def cfg_atualizar_insercoes():
        insercoes = cfg_estado["config"].get(
            "insercoesAutomaticas")
        if not isinstance(insercoes, list):
            insercoes = []
        lista_insercoes.delete(0, "end")
        for regra in insercoes:
            if isinstance(regra, dict):
                lista_insercoes.insert(
                    "end", "%s a cada %s musica(s)" % (
                        regra.get("pasta"),
                        regra.get("aCadaMusicas")))
            else:
                lista_insercoes.insert(
                    "end", "insercao invalida (%s) - "
                           "remova para salvar"
                    % _repr_curto(regra))
        if insercoes:
            sel = max(0, min(cfg_estado["sel_insercao"],
                             len(insercoes) - 1))
            cfg_estado["sel_insercao"] = sel
            lista_insercoes.selection_set(sel)
            cfg_carregar_insercao()

    def cfg_carregar_insercao():
        insercoes = cfg_estado["config"].get(
            "insercoesAutomaticas")
        if not isinstance(insercoes, list) or not insercoes:
            return
        regra = insercoes[cfg_estado["sel_insercao"]]
        era_carregando = cfg_estado["carregando"]
        cfg_estado["carregando"] = True
        try:
            if not isinstance(regra, dict):
                cfg_vars["insercao_pasta"].set("")
                cfg_vars["insercao_a_cada"].set("")
                return
            pasta_regra = regra.get("pasta", "")
            cfg_vars["insercao_pasta"].set(
                pasta_regra if isinstance(pasta_regra, str)
                else _repr_curto(pasta_regra))
            a_cada_regra = regra.get("aCadaMusicas", "")
            cfg_vars["insercao_a_cada"].set(
                a_cada_regra if isinstance(a_cada_regra, str)
                else cfg_fmt_numero(a_cada_regra)
                if isinstance(a_cada_regra, (int, float))
                and not isinstance(a_cada_regra, bool)
                else _repr_curto(a_cada_regra))
        finally:
            cfg_estado["carregando"] = era_carregando

    def cfg_aplicar_insercao():
        insercoes = cfg_estado["config"].get(
            "insercoesAutomaticas")
        if not isinstance(insercoes, list):
            raise ValueError(
                "config.insercoesAutomaticas: esperado "
                "lista de regras, veio %s (clique em "
                "+ Nova para comecar uma lista valida)"
                % _repr_curto(insercoes))
        if not insercoes:
            return
        regra = insercoes[cfg_estado["sel_insercao"]]
        if not isinstance(regra, dict):
            raise ValueError(
                "config.insercoesAutomaticas[%d]: esperado "
                "objeto {pasta, aCadaMusicas}, veio %s "
                "(remova a insercao invalida para salvar)"
                % (cfg_estado["sel_insercao"],
                   _repr_curto(regra)))
        regra["pasta"] = \
            cfg_vars["insercao_pasta"].get().strip()
        regra["aCadaMusicas"] = cfg_parse_numero(
            "insercoesAutomaticas[%d].aCadaMusicas"
            % cfg_estado["sel_insercao"],
            cfg_vars["insercao_a_cada"].get(), inteiro=True)
        cfg_marcar_sujo()
        cfg_atualizar_insercoes()

    def cfg_parse_numero(campo, texto, inteiro=False):
        # Tabela canonica v3.2.2: fracao em campo inteiro
        # (janela/supressao/repeticao/slides inclusive),
        # texto/true/null e infinito/NaN recusam nomeando
        # o campo e o digitado - nunca grava valor que o
        # motor descarta. Inteiro gigante le exato
        # (Decimal), sem float arredondar os digitos.
        bruto = str(texto).strip()
        texto = bruto.replace(",", ".")
        if inteiro:
            from decimal import Decimal, InvalidOperation
            if len(texto) > 120:
                raise ValueError(
                    "config.%s: numero gigante %r (digite "
                    "inteiro dentro da faixa do campo)"
                    % (campo, bruto[:40]))
            try:
                numero_dec = Decimal(texto)
            except InvalidOperation:
                raise ValueError(
                    "config.%s: esperado inteiro, veio %r "
                    "(texto/true/null nao vale)"
                    % (campo, bruto))
            if not numero_dec.is_finite():
                raise ValueError(
                    "config.%s: numero invalido %r "
                    "(infinito/NaN nao vale)"
                    % (campo, bruto))
            if numero_dec != numero_dec.to_integral_value():
                raise ValueError(
                    "config.%s: esperado inteiro, veio "
                    "fracao %r (o motor descarta fracao "
                    "neste campo; digite inteiro)"
                    % (campo, bruto))
            if numero_dec.adjusted() > 100:
                raise ValueError(
                    "config.%s: numero gigante %r (digite "
                    "inteiro dentro da faixa do campo)"
                    % (campo, bruto[:40]))
            return int(numero_dec)
        try:
            numero = float(texto)
        except ValueError:
            raise ValueError(
                "config.%s: numero invalido %r "
                "(texto/true/null nao vale)"
                % (campo, bruto))
        if numero != numero or numero in (
                float("inf"), float("-inf")):
            raise ValueError(
                "config.%s: numero invalido %r (infinito/"
                "NaN nao vale)" % (campo, bruto))
        return int(numero) if numero == int(numero) \
            and "." not in texto else numero

    def cfg_parse_minutos(campo, texto):
        # Estrito nomeando (v3.2.2): fracao/texto/true/
        # null/parte vazia recusam; duplicado/desordenado
        # grava canonico ordenado sem duplicar, igual ao
        # que o motor vale (tabela canonica).
        texto = str(texto).strip()
        if not texto:
            return []
        minutos = []
        for parte in texto.split(","):
            parte = parte.strip()
            if not parte or not re.fullmatch(
                    r"[+-]?\d+", parte):
                raise ValueError(
                    "config.%s: minuto invalido %r (use "
                    "lista de inteiros 0..59 separada por "
                    "virgula, ex.: 0,15,30,45; fracao/"
                    "texto/true/null nao vale)"
                    % (campo, parte))
            minutos.append(int(parte))
        return sorted(set(minutos))

    def cfg_coletar():
        """Tela -> config (sem gravar). Erro nomeia campo."""
        cfg_aplicar_bloco()
        cfg_aplicar_insercao()
        config = cfg_estado["config"]
        for campo in ("nome", "slogan", "fusoRadio",
                      "vinhetaPasta", "comerciaisModo",
                      "sinalModo", "horaCertaModo",
                      "sinalHoraOrdem"):
            config[campo] = cfg_vars[campo].get().strip()
        # Numeros pela tabela canonica (v3.2.2): so
        # volumePadrao aceita fracao; slides/janelas/
        # supressao/repeticao sao inteiros igual ao motor.
        for campo in ("volumePadrao", "slidesSegundos",
                      "vinhetaACada",
                      "comerciaisPorIntervalo",
                      "janelaComercialSegundos",
                      "sinalQuantidade",
                      "sinalJanelaSegundos",
                      "horaCertaQuantidade",
                      "horaCertaJanelaSegundos",
                      "supressaoSinalHoraMinutos",
                      "espacamentoInsercaoVinhetaMusicas",
                      "repeticaoMinimaMusicaMinutos",
                      "repeticaoMinimaArtistaMinutos"):
            config[campo] = cfg_parse_numero(
                campo, cfg_vars[campo].get(),
                inteiro=TABELA_CAMPOS_CONFIG_V322[campo][3])
        for campo in _CAMPOS_MINUTOS_V320:
            config[campo] = cfg_parse_minutos(
                campo, cfg_vars[campo].get())
        for campo, var_check in cfg_checks.items():
            config[campo] = bool(var_check.get())
        cores = config.get("cores")
        if not isinstance(cores, dict):
            cores = {}
            config["cores"] = cores
        for campo_cor, var_cor in vars_cores.items():
            cores[campo_cor] = var_cor.get().strip().lower()
        # Rede digitada sem clicar em Adicionar NAO some
        # em silencio ao salvar/fechar (v3.2.1): entra na
        # coleta (nome+link), ou nomeia o erro se so o
        # link foi digitado sem nome.
        nome_rede_pendente = var_rede_nome.get().strip()
        link_rede_pendente = var_rede_link.get().strip()
        if nome_rede_pendente or link_rede_pendente:
            if not nome_rede_pendente:
                raise ValueError(
                    "config.redes: link digitado sem nome "
                    "da rede (preencha o nome ou apague o "
                    "link; nada foi gravado)")
            problema_link = _problema_link_rede_editor(
                link_rede_pendente)
            if problema_link:
                raise ValueError(
                    "config.redes.%s: %s; nada foi gravado"
                    % (nome_rede_pendente, problema_link))
            redes_coleta = config.get("redes")
            if not isinstance(redes_coleta, dict):
                redes_coleta = {}
                config["redes"] = redes_coleta
            if nome_rede_pendente not in redes_coleta \
                    and len(redes_coleta) >= 50:
                raise ValueError(
                    "config.redes: teto de 50 botoes do "
                    "app (apague uma rede antes de "
                    "adicionar %s; nada foi gravado)"
                    % nome_rede_pendente)
            if redes_coleta.get(nome_rede_pendente) != \
                    link_rede_pendente:
                redes_coleta[nome_rede_pendente] = \
                    link_rede_pendente
                cfg_atualizar_redes()
        return config

    def salvar_config_gui():
        if estado["ocupado"]:
            status.config(
                text="Aguarde a operacao atual terminar "
                     "para salvar a configuracao.")
            return False
        try:
            config = cfg_coletar()
        except ValueError as erro:
            _perguntar(lambda: messagebox.showerror(
                "Configuracao invalida", str(erro)))
            _fechar_registrado()
            escrever("SALVAR CONFIGURACAO RECUSADO: "
                     + str(erro))
            return False
        erros, avisos_val = validar_config_editor(config)
        if erros:
            _perguntar(lambda: messagebox.showerror(
                "Configuracao invalida",
                "Nada foi gravado:\n- " + "\n- ".join(erros)))
            _fechar_registrado()
            escrever("SALVAR CONFIGURACAO RECUSADO:\n- "
                     + "\n- ".join(erros))
            return False
        # Confirmacao uniforme (v3.2.2): invalido do
        # arquivo, aviso (fuso digitado) e erro de
        # preservacao/ilegivel listam campo a campo
        # arquivo/digitado -> gravado/vale antes de
        # gravar. O que continua invalido na tela ja
        # bloqueou acima nomeando (erros).
        efeitos = _efeitos_confirmacao_editor(
            cfg_estado.get("original") or {},
            _config_editor_canonico(config),
            cfg_estado.get("invalidos") or [],
            cfg_estado.get("erro"),
            avisos_val)
        if efeitos:
            resposta_invalido = _perguntar(
                lambda: messagebox.askyesno(
                    "Confirmar efeito do salvar",
                    "Confira campo a campo o que vai "
                    "gravar e valer:\n- "
                    + "\n- ".join(efeitos[:20])
                    + ("\n- e mais %d efeito(s) nomeado(s) "
                       "no indicador/registro"
                       % (len(efeitos) - 20)
                       if len(efeitos) > 20 else "")
                    + "\n\nSalvar assim? (O config.js "
                      "original fica no backup em "
                      "backups/.)\n\n"
                      "Nao = nao grava nada."))
            if _fechar_registrado() or not resposta_invalido:
                escrever(
                    "SALVAR CONFIGURACAO NAO confirmado: "
                    "efeito nomeado ("
                    + "; ".join(efeitos[:6])
                    + "); nada foi gravado.")
                status.config(
                    text="Configuracao nao salva (efeito "
                         "nao confirmado).")
                return False
        try:
            backups, avisos = salvar_config_editor(
                base, config,
                logo_origem=cfg_estado["logo_origem"])
        except (ValueError, OSError) as erro:
            _perguntar(lambda: messagebox.showerror(
                "Salvar configuracao", str(erro)))
            _fechar_registrado()
            escrever("SALVAR CONFIGURACAO FALHOU: %s" % erro)
            return False
        cfg_estado["logo_origem"] = None
        cfg_estado["erro"] = None
        cfg_estado["invalidos"] = []
        cfg_estado["avisos"] = []
        cfg_estado["original"] = copy.deepcopy(
            _config_editor_canonico(config))
        cfg_estado["config"] = copy.deepcopy(
            _config_editor_canonico(config))
        cfg_limpar_sujo(
            "✓ Configuracao salva (config.js + manifest + "
            "titulo" + (" + logo" if backups and any(
                b.name.startswith("logo-")
                for b in backups) else "")
            + "; backups em backups/).")
        var_logo.set("logo/logo.png (atual)")
        escrever(
            "Configuracao SALVA: config.js/manifest/titulo"
            " sincronizados. Backups: "
            + (", ".join("backups/" + b.name
                         for b in backups) or "nenhum")
            + (("\nAvisos: " + "; ".join(avisos_val + avisos))
               if avisos_val or avisos else ""))
        status.config(text="Configuracao salva.")
        return True

    def recarregar_config_gui():
        if cfg_estado["sujo"]:
            resposta = _perguntar(lambda: messagebox.askyesno(
                "Recarregar configuracao",
                "Ha alteracoes nao salvas. Recarregar do "
                "arquivo e descartar as alteracoes?"))
            if _fechar_registrado() or not resposta:
                return
        config, erro, _existe = carregar_config_editor(base)
        cfg_estado["config"] = copy.deepcopy(config)
        cfg_estado["original"] = copy.deepcopy(config)
        cfg_estado["erro"] = erro
        (cfg_estado["invalidos"],
         cfg_estado["avisos"]) = validar_config_editor(config)
        cfg_estado["logo_origem"] = None
        cfg_estado["sel_bloco"] = 0
        cfg_estado["sel_insercao"] = 0
        cfg_carregar_tela()
        cfg_limpar_sujo(
            "✓ Configuracao recarregada de config.js."
            if not erro else "AVISO: " + erro)
        escrever("Configuracao recarregada do arquivo "
                 "(nada gravado).")

    def restaurar_padrao_gui():
        resposta = _perguntar(lambda: messagebox.askyesno(
            "Restaurar padrao",
            "Voltar os campos conhecidos ao padrao do "
            "pacote? (Campos desconhecidos seus sao "
            "mantidos; nada grava ate SALVAR CONFIGURACAO.)"))
        if _fechar_registrado() or not resposta:
            return
        desconhecidos = {
            campo: valor
            for campo, valor in cfg_estado["config"].items()
            if campo not in config_padrao_v320()}
        config = config_padrao_v320()
        config.update(desconhecidos)
        cfg_estado["config"] = config
        # Invalidos/erro/avisos do arquivo continuam:
        # salvar o padrao por cima confirma o efeito
        # arquivo -> gravado (v3.2.2).
        cfg_estado["logo_origem"] = None
        cfg_estado["sel_bloco"] = 0
        cfg_estado["sel_insercao"] = 0
        cfg_carregar_tela()
        cfg_estado["sujo"] = False
        cfg_marcar_sujo()
        escrever("Padrao restaurado na tela (ainda nao "
                 "salvo; SALVAR CONFIGURACAO grava com "
                 "backup).")

    def previa_config_gui():
        try:
            config = copy.deepcopy(cfg_coletar())
        except ValueError as erro:
            texto_previa.delete("1.0", "end")
            texto_previa.insert(
                "end", "Previa recusada: " + str(erro))
            return
        erros, _avisos = validar_config_editor(config)
        if erros:
            texto_previa.delete("1.0", "end")
            texto_previa.insert(
                "end", "Previa recusada, configuracao "
                       "invalida:\n- " + "\n- ".join(erros))
            return
        texto_previa.delete("1.0", "end")
        texto_previa.insert(
            "end",
            (cfg_texto_invalidos() + "\nPrevia com o valor "
             "da tela (ainda nao salvo).\n"
             if cfg_texto_invalidos() else "")
            + "Calculando a linha do dia pelo motor...")
        btn_previa_dia.config(state="disabled")

        def trabalho_previa():
            texto, _ok = previa_linha_dia(base, config)

            def fim_previa():
                texto_previa.delete("1.0", "end")
                texto_previa.insert(
                    "end",
                    (cfg_texto_invalidos()
                     + "\nPrevia com o valor da tela "
                       "(ainda nao salvo).\n"
                     if cfg_texto_invalidos()
                     else "") + texto)
                btn_previa_dia.config(state="normal")
            janela.after(0, fim_previa)
        threading.Thread(target=trabalho_previa,
                         daemon=True).start()

    def escolher_logo_gui():
        caminho_logo = filedialog.askopenfilename(
            parent=janela, title="Escolher logo PNG",
            filetypes=[("Imagem PNG", "*.png"),
                       ("Todos os arquivos", "*.*")])
        if not caminho_logo:
            return False
        # Logo inutil recusa na escolha, nomeando arquivo
        # e motivo (v3.2.2) - nao espera o salvar.
        try:
            dados_logo = Path(caminho_logo).read_bytes()
        except OSError as erro_logo:
            _perguntar(lambda: messagebox.showerror(
                "Logo",
                "logo escolhida ilegivel (%s): %s; nada "
                "foi escolhido nem gravado."
                % (_nome_seguro(Path(caminho_logo).name),
                   erro_logo)))
            _fechar_registrado()
            escrever("LOGO RECUSADA: %s ilegivel (%s)."
                     % (_nome_seguro(
                         Path(caminho_logo).name),
                        erro_logo))
            return False
        if len(dados_logo) > 10_000_000:
            motivo_logo = ("logo gigante (>10 MB): "
                           "reduza a imagem")
        else:
            motivo_logo = _motivo_png_editor_inutil(
                dados_logo)
        if motivo_logo:
            _perguntar(lambda: messagebox.showerror(
                "Logo",
                "logo escolhida recusada (%s): %s. "
                "Escolha um PNG de verdade; nada foi "
                "escolhido nem gravado."
                % (_nome_seguro(Path(caminho_logo).name),
                   motivo_logo)))
            _fechar_registrado()
            escrever("LOGO RECUSADA: %s: %s."
                     % (_nome_seguro(
                         Path(caminho_logo).name),
                        motivo_logo))
            return False
        cfg_estado["logo_origem"] = caminho_logo
        var_logo.set(caminho_logo
                     + " (copia p/ logo/logo.png ao salvar)")
        cfg_marcar_sujo()
        return True

    def rede_adicionar_gui():
        nome_rede = var_rede_nome.get().strip()
        link_rede = var_rede_link.get().strip()
        if not nome_rede:
            _perguntar(lambda: messagebox.showerror(
                "Redes", "config.redes: preencha o nome "
                         "da rede."))
            _fechar_registrado()
            return False
        problema_link = _problema_link_rede_editor(
            link_rede)
        if problema_link:
            _perguntar(lambda: messagebox.showerror(
                "Redes",
                "config.redes.%s: %s."
                % (nome_rede, problema_link)))
            _fechar_registrado()
            escrever("REDE RECUSADA: config.redes.%s: %s; "
                     "nao foi adicionada."
                     % (nome_rede, problema_link))
            return False
        redes = cfg_estado["config"].get("redes")
        if not isinstance(redes, dict):
            redes = {}
            cfg_estado["config"]["redes"] = redes
        if nome_rede not in redes and len(redes) >= 50:
            _perguntar(lambda: messagebox.showerror(
                "Redes",
                "config.redes: teto de 50 botoes do app "
                "(apague uma rede antes de adicionar %s)."
                % nome_rede))
            _fechar_registrado()
            escrever("REDE RECUSADA: config.redes no teto "
                     "de 50 botoes do app.")
            return False
        redes[nome_rede] = link_rede
        cfg_marcar_sujo()
        cfg_atualizar_redes()
        return True

    def rede_remover_gui():
        selecao = lista_redes.curselection()
        redes = cfg_estado["config"].get("redes")
        if not isinstance(redes, dict):
            return
        nomes = list(redes)
        if not selecao or selecao[0] >= len(nomes):
            return
        nome_removida = nomes[selecao[0]]
        del redes[nome_removida]
        # Limpa os campos p/ a coleta nao re-adicionar a
        # rede removida como "digitada" (v3.2.1).
        era = cfg_estado["carregando"]
        cfg_estado["carregando"] = True
        try:
            if var_rede_nome.get().strip() == nome_removida:
                var_rede_nome.set("")
                var_rede_link.set("")
        finally:
            cfg_estado["carregando"] = era
        cfg_marcar_sujo()
        cfg_atualizar_redes()

    def rede_selecionada(_evento=None):
        selecao = lista_redes.curselection()
        redes = cfg_estado["config"].get("redes")
        if not isinstance(redes, dict):
            return
        nomes = list(redes)
        if not selecao or selecao[0] >= len(nomes):
            return
        nome_rede = nomes[selecao[0]]
        era = cfg_estado["carregando"]
        cfg_estado["carregando"] = True
        try:
            var_rede_nome.set(nome_rede)
            link_sel = redes[nome_rede]
            var_rede_link.set(
                link_sel if isinstance(link_sel, str)
                else "")
        finally:
            cfg_estado["carregando"] = era

    def bloco_novo_gui():
        blocos = cfg_estado["config"].get("blocos")
        if not isinstance(blocos, list):
            blocos = []
            cfg_estado["config"]["blocos"] = blocos
        blocos.append({
            "nome": "Novo bloco", "inicio": "00:00",
            "fim": "01:00", "dias": [0, 1, 2, 3, 4, 5, 6],
            "pasta": "todas"})
        cfg_estado["sel_bloco"] = len(blocos) - 1
        cfg_marcar_sujo()
        cfg_atualizar_blocos()

    def bloco_duplicar_gui():
        blocos = cfg_estado["config"].get("blocos")
        if not isinstance(blocos, list):
            blocos = []
        if not blocos:
            return
        blocos.insert(cfg_estado["sel_bloco"] + 1,
                      copy.deepcopy(
                          blocos[cfg_estado["sel_bloco"]]))
        cfg_estado["sel_bloco"] += 1
        cfg_marcar_sujo()
        cfg_atualizar_blocos()

    def bloco_remover_gui():
        blocos = cfg_estado["config"].get("blocos")
        if not isinstance(blocos, list):
            blocos = []
        if not blocos:
            return
        del blocos[cfg_estado["sel_bloco"]]
        cfg_estado["sel_bloco"] = max(
            0, cfg_estado["sel_bloco"] - 1)
        cfg_marcar_sujo()
        cfg_atualizar_blocos()

    def bloco_selecionado(_evento=None):
        selecao = lista_blocos.curselection()
        if selecao:
            cfg_estado["sel_bloco"] = selecao[0]
            cfg_carregar_bloco()

    def insercao_nova_gui():
        insercoes = cfg_estado["config"].get(
            "insercoesAutomaticas")
        if not isinstance(insercoes, list):
            insercoes = []
            cfg_estado["config"]["insercoesAutomaticas"] = \
                insercoes
        insercoes.append({"pasta": "chamadas",
                          "aCadaMusicas": 8})
        cfg_estado["sel_insercao"] = len(insercoes) - 1
        cfg_marcar_sujo()
        cfg_atualizar_insercoes()

    def insercao_duplicar_gui():
        insercoes = cfg_estado["config"].get(
            "insercoesAutomaticas")
        if not isinstance(insercoes, list):
            insercoes = []
        if not insercoes:
            return
        insercoes.insert(
            cfg_estado["sel_insercao"] + 1,
            copy.deepcopy(
                insercoes[cfg_estado["sel_insercao"]]))
        cfg_estado["sel_insercao"] += 1
        cfg_marcar_sujo()
        cfg_atualizar_insercoes()

    def insercao_remover_gui():
        insercoes = cfg_estado["config"].get(
            "insercoesAutomaticas")
        if not isinstance(insercoes, list):
            insercoes = []
        if not insercoes:
            return
        del insercoes[cfg_estado["sel_insercao"]]
        cfg_estado["sel_insercao"] = max(
            0, cfg_estado["sel_insercao"] - 1)
        cfg_marcar_sujo()
        cfg_atualizar_insercoes()

    def insercao_selecionada(_evento=None):
        selecao = lista_insercoes.curselection()
        if selecao:
            cfg_estado["sel_insercao"] = selecao[0]
            cfg_carregar_insercao()

    def aplicar_bloco_gui():
        try:
            cfg_aplicar_bloco()
        except ValueError as erro:
            _perguntar(lambda: messagebox.showerror(
                "Bloco invalido", str(erro)))
            _fechar_registrado()

    def aplicar_insercao_gui():
        try:
            cfg_aplicar_insercao()
        except ValueError as erro:
            _perguntar(lambda: messagebox.showerror(
                "Insercao invalida", str(erro)))
            _fechar_registrado()

    for btn_salvar_cfg in cfg_botoes_salvar:
        btn_salvar_cfg.config(command=salvar_config_gui)
    btn_recarregar_radio.config(command=recarregar_config_gui)
    btn_recarregar_auto.config(command=recarregar_config_gui)
    btn_padrao_radio.config(command=restaurar_padrao_gui)
    btn_padrao_auto.config(command=restaurar_padrao_gui)
    btn_logo.config(command=escolher_logo_gui)
    btn_rede_add.config(command=rede_adicionar_gui)
    btn_rede_rem.config(command=rede_remover_gui)
    lista_redes.bind("<<ListboxSelect>>", rede_selecionada)
    btn_bloco_novo.config(command=bloco_novo_gui)
    btn_bloco_dup.config(command=bloco_duplicar_gui)
    btn_bloco_rem.config(command=bloco_remover_gui)
    btn_bloco_aplicar.config(command=aplicar_bloco_gui)
    lista_blocos.bind("<<ListboxSelect>>", bloco_selecionado)
    btn_ins_nova.config(command=insercao_nova_gui)
    btn_ins_dup.config(command=insercao_duplicar_gui)
    btn_ins_rem.config(command=insercao_remover_gui)
    btn_ins_aplicar.config(command=aplicar_insercao_gui)
    lista_insercoes.bind("<<ListboxSelect>>",
                         insercao_selecionada)
    btn_previa_dia.config(command=previa_config_gui)
    cfg_carregar_tela()
    if cfg_texto_invalidos():
        escrever("AVISO: " + cfg_texto_invalidos())
    if cfg_erro or cfg_texto_invalidos():
        cfg_limpar_sujo(cfg_texto_invalidos())
    elif not cfg_existe:
        cfg_limpar_sujo(
            "Sem config.js: padroes carregados; edite e "
            "clique em SALVAR CONFIGURACAO para gravar.")
    else:
        cfg_limpar_sujo(
            "✓ Configuracao carregada de config.js.")

    # ------------------------------------------------ aba Programacao
    # Eventos por horario + sequencia de passos na ordem dele. Editar aqui
    # NAO grava: so "Salvar programacao" grava programacao.js (validacao
    # fail-closed nomeando evento/passo, backup datado, troca atomica).
    prog_carregada, prog_erro, prog_existe = carregar_programacao(base)
    prog_estado = {"prog": copy.deepcopy(prog_carregada), "sujo": False,
                   "sel_evento": 0, "sel_passo": 0, "carregando": True}

    rotulo_quebravel(aba_prog, (
        "Evento comeca no horario e toca os passos NA ORDEM da lista; "
        "depois preenche ate o proximo evento (sem buraco). Modelo "
        "07:05/07:35 editavel: edite, apague ou desative a vontade.")).pack(
        fill="x", padx=10, pady=(10, 4))
    rotulo_pendencia = rotulo_quebravel(aba_prog, "", fg="#555555")
    rotulo_pendencia.pack(fill="x", padx=10)

    corpo = tk.Frame(aba_prog)
    corpo.pack(fill="both", expand=True, padx=10, pady=6)
    corpo.columnconfigure(1, weight=1)
    corpo.rowconfigure(0, weight=1)

    # --- coluna esquerda: lista de eventos + salvar (botoes sempre
    # visiveis: a lista encolhe, os botoes nao somem da janela)
    esquerda = tk.Frame(corpo, width=252)
    esquerda.grid(row=0, column=0, rowspan=2, sticky="ns", padx=(0, 10))
    esquerda.grid_propagate(False)
    esquerda.columnconfigure(0, weight=1)
    esquerda.rowconfigure(1, weight=1)
    tk.Label(esquerda, text="Eventos (por horario)", anchor="w",
             font=("TkDefaultFont", 10, "bold")).grid(
        row=0, column=0, sticky="ew")
    lista_eventos = tk.Listbox(esquerda, height=3, width=24,
                               exportselection=False)
    lista_eventos.grid(row=1, column=0, sticky="nsew", pady=4)
    linha_ev = tk.Frame(esquerda)
    linha_ev.grid(row=2, column=0, sticky="ew")
    for coluna in range(3):
        linha_ev.columnconfigure(coluna, weight=1)
    btn_novo_evento = tk.Button(linha_ev, text="+ Novo")
    btn_novo_evento.grid(row=0, column=0, sticky="ew",
                         padx=2, pady=2, ipady=3)
    btn_dup_evento = tk.Button(linha_ev, text="Duplicar")
    btn_dup_evento.grid(row=0, column=1, sticky="ew", padx=2, pady=2,
                        ipady=3)
    btn_rem_evento = tk.Button(linha_ev, text="Remover")
    btn_rem_evento.grid(row=0, column=2, sticky="ew", padx=2, pady=2,
                        ipady=3)
    btn_salvar_prog = tk.Button(
        esquerda, text="SALVAR PROGRAMACAO",
        font=("TkDefaultFont", 11, "bold"))
    btn_salvar_prog.grid(row=3, column=0, sticky="ew", pady=(8, 4),
                         ipady=5)
    btn_recarregar = tk.Button(esquerda, text="Recarregar do arquivo")
    btn_recarregar.grid(row=4, column=0, sticky="ew", pady=2, ipady=3)
    btn_modelo = tk.Button(esquerda, text="Modelo 07:05 / 07:35")
    btn_modelo.grid(row=5, column=0, sticky="ew", pady=2, ipady=3)
    btn_pastas = tk.Button(esquerda, text="Atualizar pastas detectadas")
    btn_pastas.grid(row=6, column=0, sticky="ew", pady=2, ipady=3)

    # --- coluna direita com rolagem nos DOIS eixos: editor do evento
    # + passos. Conteudo estreito o bastante para caber em 980x660
    # sem rolagem horizontal; no tamanho minimo (760x540) as barras
    # vertical e horizontal alcancam tudo, sem coluna cortada.
    canvas = tk.Canvas(corpo, highlightthickness=0, width=380,
                       height=300)
    rolagem_v = ttk.Scrollbar(corpo, orient="vertical",
                              command=canvas.yview)
    rolagem_h = ttk.Scrollbar(corpo, orient="horizontal",
                              command=canvas.xview)
    direita = tk.Frame(canvas)
    janela_direita = canvas.create_window((0, 0), window=direita,
                                          anchor="nw")

    def _ajustar_direita(_evento=None):
        canvas.configure(scrollregion=canvas.bbox("all"))
        largura = max(canvas.winfo_width(), direita.winfo_reqwidth())
        canvas.itemconfigure(janela_direita, width=largura)
    direita.bind("<Configure>", _ajustar_direita)
    canvas.bind("<Configure>", _ajustar_direita)
    canvas.configure(yscrollcommand=rolagem_v.set,
                     xscrollcommand=rolagem_h.set)
    canvas.grid(row=0, column=1, sticky="nsew")
    rolagem_v.grid(row=0, column=2, sticky="ns")
    rolagem_h.grid(row=1, column=1, sticky="ew")

    def _dentro_da_direita(widget):
        atual = widget
        while atual is not None:
            if atual is canvas:
                return True
            atual = atual.master
        return False

    def _roda_mouse(evento):
        # So rola a coluna direita com o mouse sobre ela (o registro
        # da aba Grade mantem a rolagem propria); Shift = horizontal.
        alvo = janela.winfo_containing(evento.x_root, evento.y_root)
        if alvo is None or not _dentro_da_direita(alvo):
            return
        passos = int(-evento.delta / 120) or (
            -1 if evento.delta > 0 else 1)
        if evento.state & 0x0001:  # Shift
            canvas.xview_scroll(passos, "units")
        else:
            canvas.yview_scroll(passos, "units")

    def _roda_linux(evento):
        alvo = janela.winfo_containing(evento.x_root, evento.y_root)
        if alvo is None or not _dentro_da_direita(alvo):
            return
        passos = -1 if evento.num == 4 else 1
        if evento.state & 0x0001:
            canvas.xview_scroll(passos, "units")
        else:
            canvas.yview_scroll(passos, "units")
    janela.bind_all("<MouseWheel>", _roda_mouse)
    janela.bind_all("<Button-4>", _roda_linux)
    janela.bind_all("<Button-5>", _roda_linux)

    var_horario = tk.StringVar()
    var_nome = tk.StringVar()
    var_ativo = tk.BooleanVar(value=True)
    var_modo = tk.StringVar(value="Cortar ja no horario")
    var_janela = tk.IntVar(value=180)
    vars_dias = [tk.BooleanVar(value=True) for _ in range(7)]

    grade_ev = tk.Frame(direita)
    grade_ev.pack(fill="x", pady=4)
    grade_ev.columnconfigure(1, weight=1)
    tk.Label(grade_ev, text="Horario (HH:MM):").grid(
        row=0, column=0, sticky="w")
    entrada_horario = tk.Entry(grade_ev, textvariable=var_horario, width=9)
    entrada_horario.grid(row=0, column=1, sticky="w", padx=6)
    check_ativo = tk.Checkbutton(grade_ev, text="Evento ativo",
                                 variable=var_ativo)
    check_ativo.grid(row=0, column=2, sticky="w")
    tk.Label(grade_ev, text="Nome do bloco/programa:").grid(
        row=1, column=0, sticky="w", pady=4)
    entrada_nome = tk.Entry(grade_ev, textvariable=var_nome, width=30)
    entrada_nome.grid(row=1, column=1, columnspan=2, sticky="ew",
                      padx=6, pady=4)
    tk.Label(grade_ev, text="Ao comecar:").grid(
        row=2, column=0, sticky="w")
    combo_modo = ttk.Combobox(
        grade_ev, textvariable=var_modo, state="readonly", width=28,
        values=["Cortar ja no horario", "Aguardar fim do item atual"])
    combo_modo.grid(row=2, column=1, columnspan=2, sticky="w", padx=6)
    tk.Label(grade_ev, text="Janela aguardar (s):").grid(
        row=3, column=0, sticky="w", pady=4)
    spin_janela = tk.Spinbox(grade_ev, from_=0, to=3600, increment=30,
                             textvariable=var_janela, width=9)
    spin_janela.grid(row=3, column=1, sticky="w", padx=6, pady=4)

    linha_dias = tk.Frame(direita)
    linha_dias.pack(fill="x", pady=4)
    tk.Label(linha_dias, text="Dias:").pack(side="left")
    checks_dias = []
    for i, nome_dia in enumerate(DIAS_NOMES):
        check_dia = tk.Checkbutton(linha_dias, text=nome_dia,
                                   variable=vars_dias[i])
        check_dia.pack(side="left")
        checks_dias.append(check_dia)
    linha_dias_btn = tk.Frame(direita)
    linha_dias_btn.pack(fill="x")
    btn_dias_todos = tk.Button(linha_dias_btn, text="Todos")
    btn_dias_semana = tk.Button(linha_dias_btn, text="Seg-Sex")
    btn_dias_fds = tk.Button(linha_dias_btn, text="Fim de semana")
    for b in (btn_dias_todos, btn_dias_semana, btn_dias_fds):
        b.pack(side="left", padx=3, pady=2, ipady=2)

    tk.Label(direita, anchor="w", font=("TkDefaultFont", 10, "bold"),
             text="Sequencia de passos (na ordem que toca):").pack(
        fill="x", pady=(10, 2))
    lista_passos = tk.Listbox(direita, height=7, width=52,
                              exportselection=False)
    lista_passos.pack(fill="x", pady=2)
    linha_passos = tk.Frame(direita)
    linha_passos.pack(fill="x")
    for coluna in range(3):
        linha_passos.columnconfigure(coluna, weight=1)
    btn_add_passo = tk.Button(linha_passos, text="+ Adicionar passo")
    btn_subir = tk.Button(linha_passos, text="Subir")
    btn_descer = tk.Button(linha_passos, text="Descer")
    btn_dup_passo = tk.Button(linha_passos, text="Duplicar passo")
    btn_rem_passo = tk.Button(linha_passos, text="Remover passo")
    for posicao, b in enumerate((btn_add_passo, btn_subir, btn_descer,
                                 btn_dup_passo, btn_rem_passo)):
        b.grid(row=posicao // 3, column=posicao % 3, sticky="ew",
               padx=2, pady=2, ipady=4)

    TIPOS_GUI = [("pasta", "Pasta (qualquer pasta do projeto)"),
                 ("arquivo", "Arquivo especifico (nome do arquivo)"),
                 ("sinal", "Sinal de hora"),
                 ("hora-certa", "Hora certa (hora do evento)"),
                 ("vinheta", "Vinheta (rotacao padrao)"),
                 ("comercial", "Comercial (pasta comerciais)")]
    rotulo_por_tipo = dict(TIPOS_GUI)
    tipo_por_rotulo = {v: k for k, v in TIPOS_GUI}
    var_tipo = tk.StringVar(value=rotulo_por_tipo["pasta"])
    var_pasta = tk.StringVar(value="musicas/manha")
    var_arquivo = tk.StringVar()
    var_qtd = tk.IntVar(value=1)
    var_ate = tk.BooleanVar(value=False)

    grade_passo = tk.Frame(direita)
    grade_passo.pack(fill="x", pady=8)
    grade_passo.columnconfigure(1, weight=1)
    tk.Label(grade_passo, text="Tipo do passo:").grid(
        row=0, column=0, sticky="w")
    combo_tipo = ttk.Combobox(
        grade_passo, textvariable=var_tipo, state="readonly", width=36,
        values=[v for _k, v in TIPOS_GUI])
    combo_tipo.grid(row=0, column=1, sticky="ew", padx=6)
    tk.Label(grade_passo, text="Pasta:").grid(
        row=1, column=0, sticky="w", pady=4)
    combo_pasta = ttk.Combobox(grade_passo, textvariable=var_pasta,
                               width=36, values=detectar_pastas(base))
    combo_pasta.grid(row=1, column=1, sticky="ew", padx=6, pady=4)
    tk.Label(grade_passo, text="Arquivo:").grid(
        row=2, column=0, sticky="w")
    entrada_arquivo = tk.Entry(grade_passo, textvariable=var_arquivo,
                               width=36)
    entrada_arquivo.grid(row=2, column=1, sticky="ew", padx=6)
    btn_procurar = tk.Button(grade_passo, text="Procurar no projeto...")
    btn_procurar.grid(row=3, column=1, sticky="w", padx=6, pady=4,
                      ipady=3)
    tk.Label(grade_passo, text="Quantidade:").grid(
        row=4, column=0, sticky="w", pady=4)
    spin_qtd = tk.Spinbox(grade_passo, from_=1, to=999,
                          textvariable=var_qtd, width=9)
    spin_qtd.grid(row=4, column=1, sticky="w", padx=6, pady=4)
    check_ate = tk.Checkbutton(
        grade_passo, variable=var_ate, anchor="w", justify="left",
        wraplength=420,
        text="Ate o proximo evento (preenche com esta pasta + regras "
             "automaticas; precisa ser o ultimo passo)")
    check_ate.grid(row=5, column=0, columnspan=2, sticky="ew")
    # wraplength FIXO aqui: rotulo quebravel dinamico dentro do canvas
    # realimenta a largura pedida e estica a coluna sem fim.
    tk.Label(direita, anchor="w", justify="left", fg="#555555",
             wraplength=430, text=(
        "Arquivo especifico: caminho dentro da pasta da radio, ex. "
        "comerciais/mercado.mp3 - toca exatamente ele. "
        "Pasta nova: crie a pasta no PC, ponha os MP3, clique em "
        "\"Atualizar pastas detectadas\" e gere a grade.js de novo.")).pack(
        fill="x", pady=6)

    # ----- estado/edicao da programacao (nada grava sem Salvar) -----
    def eventos():
        prog = prog_estado["prog"]
        if not isinstance(prog, dict):
            prog_estado["prog"] = prog = {"eventos": []}
        if not isinstance(prog.get("eventos"), list):
            prog["eventos"] = []
        return prog["eventos"]

    def evento_sel():
        evs = eventos()
        if not evs:
            return None
        prog_estado["sel_evento"] = max(
            0, min(prog_estado["sel_evento"], len(evs) - 1))
        ev = evs[prog_estado["sel_evento"]]
        return ev if isinstance(ev, dict) else None

    def passo_sel():
        ev = evento_sel()
        passos = ev.get("passos") if ev else None
        if not isinstance(passos, list) or not passos:
            return None
        prog_estado["sel_passo"] = max(
            0, min(prog_estado["sel_passo"], len(passos) - 1))
        passo = passos[prog_estado["sel_passo"]]
        return passo if isinstance(passo, dict) else None

    def marcar_sujo():
        if prog_estado["carregando"]:
            return
        prog_estado["sujo"] = True
        if estado["ocupado"] and estado["tipo_ocupado"] in (
                "gerar", "resumo"):
            estado["editou_durante"] = True
        rotulo_pendencia.config(
            text="● Alteracoes NAO salvas - clique em SALVAR PROGRAMACAO "
                 "(editar nao grava sozinho).", fg="#b00020")

    def limpar_sujo(texto):
        prog_estado["sujo"] = False
        rotulo_pendencia.config(text=texto, fg="#555555")

    def rotulo_evento_lista(ev):
        if not isinstance(ev, dict):
            return "Evento invalido (%s)" % _nome_tipo(ev)
        dias_brutos = ev.get("dias")
        dias = _dias_unicos_validos(dias_brutos)[0]
        if dias == [0, 1, 2, 3, 4, 5, 6]:
            dias_txt = "todos"
        elif dias == [1, 2, 3, 4, 5]:
            dias_txt = "seg-sex"
        elif dias == [0, 6]:
            dias_txt = "fds"
        else:
            dias_txt = "/".join(DIAS_NOMES[d] for d in dias)
        nome = ev.get("nome")
        return "%s  %s (%s)%s" % (
            _horario_texto(ev),
            _nome_seguro(nome) if isinstance(nome, str) else "",
            dias_txt, "" if ev.get("ativo", True) else " [inativo]")

    def refrescar_listas():
        prog_estado["carregando"] = True
        try:
            lista_eventos.delete(0, "end")
            for ev in eventos():
                lista_eventos.insert("end", rotulo_evento_lista(ev))
            if eventos():
                lista_eventos.selection_set(prog_estado["sel_evento"])
                lista_eventos.see(prog_estado["sel_evento"])
            lista_passos.delete(0, "end")
            ev = evento_sel()
            passos = ev.get("passos") if ev else None
            if isinstance(passos, list):
                for j, passo in enumerate(passos):
                    lista_passos.insert(
                        "end", "%d. %s" % (j + 1, descricao_passo(passo)))
                if passos:
                    lista_passos.selection_set(prog_estado["sel_passo"])
                    lista_passos.see(prog_estado["sel_passo"])
        finally:
            prog_estado["carregando"] = False

    def carregar_editor():
        prog_estado["carregando"] = True
        try:
            ev = evento_sel()
            horario = ev.get("horario") if ev else ""
            nome = ev.get("nome") if ev else ""
            var_horario.set(horario if isinstance(horario, str) else "")
            var_nome.set(nome if isinstance(nome, str) else "")
            var_ativo.set(bool(ev.get("ativo", True)) if ev else True)
            var_modo.set("Aguardar fim do item atual"
                         if ev and ev.get("inicioModo") == "aguardar"
                         else "Cortar ja no horario")
            try:
                var_janela.set(int(ev.get("janelaSegundos", 180)) if ev else 180)
            except (TypeError, ValueError, OverflowError):
                var_janela.set(180)
            dias_brutos = ev.get("dias") if ev else None
            dias = (set(_dias_unicos_validos(dias_brutos)[0])
                    if isinstance(dias_brutos, list)
                    else set(range(7)))
            for i in range(7):
                vars_dias[i].set(i in dias)
            passo = passo_sel()
            if passo:
                var_tipo.set(rotulo_por_tipo.get(passo.get("tipo", "pasta"),
                                                 rotulo_por_tipo["pasta"]))
                pasta = passo.get("pasta", "musicas/manha")
                arquivo = passo.get("arquivo", "")
                var_pasta.set(pasta if isinstance(pasta, str)
                              else "musicas/manha")
                var_arquivo.set(arquivo if isinstance(arquivo, str)
                                else "")
                try:
                    var_qtd.set(int(passo.get("quantidade", 1)))
                except (TypeError, ValueError):
                    var_qtd.set(1)
                var_ate.set(bool(passo.get("ateProximoEvento")))
            atualizar_campos_passo()
        finally:
            prog_estado["carregando"] = False
        refrescar_listas()

    def atualizar_campos_passo():
        tipo = tipo_por_rotulo.get(var_tipo.get(), "pasta")
        combo_pasta.config(state="normal" if tipo == "pasta" else "disabled")
        entrada_arquivo.config(
            state="normal" if tipo == "arquivo" else "disabled")
        btn_procurar.config(
            state="normal" if tipo == "arquivo" else "disabled")
        check_ate.config(
            state="normal" if tipo in ("pasta", "vinheta", "comercial")
            else "disabled")
        spin_qtd.config(state="disabled" if var_ate.get() else "normal")

    def coletar_evento(*_args):
        if prog_estado["carregando"]:
            return
        ev = evento_sel()
        if not ev:
            return
        ev["horario"] = var_horario.get().strip()
        ev["nome"] = var_nome.get()
        ev["ativo"] = bool(var_ativo.get())
        ev["inicioModo"] = ("aguardar"
                            if var_modo.get().startswith("Aguardar")
                            else "cortar")
        try:
            ev["janelaSegundos"] = int(var_janela.get())
        except (tk.TclError, ValueError):
            ev["janelaSegundos"] = 180
        ev["dias"] = [i for i in range(7) if vars_dias[i].get()]
        marcar_sujo()
        refrescar_listas()

    def coletar_passo(*_args):
        if prog_estado["carregando"]:
            return
        passo = passo_sel()
        if not passo:
            return
        tipo = tipo_por_rotulo.get(var_tipo.get(), "pasta")
        passo["tipo"] = tipo
        if tipo == "pasta":
            passo["pasta"] = var_pasta.get().strip()
        else:
            passo.pop("pasta", None)
        if tipo == "arquivo":
            passo["arquivo"] = var_arquivo.get().strip()
        else:
            passo.pop("arquivo", None)
        try:
            passo["quantidade"] = int(var_qtd.get())
        except (tk.TclError, ValueError):
            passo["quantidade"] = 1
        if var_ate.get() and tipo in ("pasta", "vinheta", "comercial"):
            passo["ateProximoEvento"] = True
        else:
            passo.pop("ateProximoEvento", None)
        marcar_sujo()
        atualizar_campos_passo()
        refrescar_listas()

    for var in (var_horario, var_nome, var_ativo, var_modo, var_janela):
        var.trace_add("write", coletar_evento)
    for var in vars_dias:
        var.trace_add("write", coletar_evento)
    for var in (var_tipo, var_pasta, var_arquivo, var_qtd, var_ate):
        var.trace_add("write", coletar_passo)

    def ao_selecionar_evento(_evento=None):
        if prog_estado["carregando"]:
            return
        selecao = lista_eventos.curselection()
        if selecao:
            prog_estado["sel_evento"] = selecao[0]
            prog_estado["sel_passo"] = 0
            carregar_editor()

    def ao_selecionar_passo(_evento=None):
        if prog_estado["carregando"]:
            return
        selecao = lista_passos.curselection()
        if selecao:
            prog_estado["sel_passo"] = selecao[0]
            carregar_editor()

    lista_eventos.bind("<<ListboxSelect>>", ao_selecionar_evento)
    lista_passos.bind("<<ListboxSelect>>", ao_selecionar_passo)

    def minutos_horario(texto, padrao=8 * 60):
        m = re.match(r"^([0-9]{1,2}):([0-9]{2})$", str(texto or "").strip())
        if not m:
            return padrao
        return (int(m.group(1)) * 60 + int(m.group(2))) % 1440

    def novo_evento():
        ev = {"horario": "08:00", "nome": "Novo programa",
              "dias": [0, 1, 2, 3, 4, 5, 6], "ativo": True,
              "inicioModo": "cortar", "janelaSegundos": 180,
              "passos": [{"tipo": "pasta", "pasta": "musicas/manha",
                          "ateProximoEvento": True}]}
        eventos().append(ev)
        prog_estado["sel_evento"] = len(eventos()) - 1
        prog_estado["sel_passo"] = 0
        marcar_sujo()
        carregar_editor()
        entrada_horario.focus_set()
        entrada_horario.select_range(0, "end")

    def duplicar_evento():
        ev = evento_sel()
        if not ev:
            return
        copia = copy.deepcopy(ev)
        minutos = (minutos_horario(ev.get("horario")) + 5) % 1440
        copia["horario"] = "%02d:%02d" % (minutos // 60, minutos % 60)
        copia["nome"] = str(ev.get("nome", "")) + " (copia)"
        eventos().append(copia)
        prog_estado["sel_evento"] = len(eventos()) - 1
        prog_estado["sel_passo"] = 0
        marcar_sujo()
        carregar_editor()

    def remover_evento():
        ev = evento_sel()
        if not ev:
            return
        resposta = _perguntar(lambda: messagebox.askyesno(
            "Remover evento",
            "Remover o evento %s?" % rotulo_evento_lista(ev)))
        if _fechar_registrado() or not resposta:
            return
        del eventos()[prog_estado["sel_evento"]]
        prog_estado["sel_evento"] = max(0, prog_estado["sel_evento"] - 1)
        prog_estado["sel_passo"] = 0
        marcar_sujo()
        carregar_editor()

    def adicionar_passo():
        ev = evento_sel()
        if not ev:
            _perguntar(lambda: messagebox.showinfo(
                "Programacao",
                "Crie ou selecione um evento primeiro."))
            _fechar_registrado()
            return
        passos = ev.setdefault("passos", [])
        pos = min(prog_estado["sel_passo"] + 1, len(passos)) if passos else 0
        passos.insert(pos, {"tipo": "pasta", "pasta": "musicas/manha",
                            "quantidade": 1})
        prog_estado["sel_passo"] = pos
        marcar_sujo()
        carregar_editor()

    def mover_passo(delta):
        ev = evento_sel()
        if not ev or not ev.get("passos"):
            return
        i = prog_estado["sel_passo"]
        j = i + delta
        if j < 0 or j >= len(ev["passos"]):
            return
        ev["passos"][i], ev["passos"][j] = ev["passos"][j], ev["passos"][i]
        prog_estado["sel_passo"] = j
        marcar_sujo()
        carregar_editor()

    def duplicar_passo():
        ev = evento_sel()
        passo = passo_sel()
        if not ev or not passo:
            return
        ev["passos"].insert(prog_estado["sel_passo"] + 1,
                            copy.deepcopy(passo))
        prog_estado["sel_passo"] += 1
        marcar_sujo()
        carregar_editor()

    def remover_passo():
        ev = evento_sel()
        if not ev or not ev.get("passos"):
            return
        del ev["passos"][prog_estado["sel_passo"]]
        prog_estado["sel_passo"] = max(0, prog_estado["sel_passo"] - 1)
        marcar_sujo()
        carregar_editor()

    def procurar_arquivo():
        escolhido = _perguntar(lambda: filedialog.askopenfilename(
            title="Arquivo especifico (dentro da pasta da radio)",
            initialdir=str(base),
            filetypes=[("MP3", "*.mp3"), ("Todos", "*.*")]))
        if _fechar_registrado() or not escolhido:
            return
        try:
            rel = Path(escolhido).resolve().relative_to(base.resolve())
        except ValueError:
            _perguntar(lambda: messagebox.showerror(
                "Arquivo especifico",
                "O arquivo precisa estar DENTRO da pasta da radio:\n"
                + str(base)))
            _fechar_registrado()
            return
        var_arquivo.set(rel.as_posix())

    def definir_dias(dias):
        prog_estado["carregando"] = True
        try:
            for i in range(7):
                vars_dias[i].set(i in dias)
        finally:
            prog_estado["carregando"] = False
        coletar_evento()

    def _travar_edicao(travar):
        """Durante Salvar: editar/salvar/gerar bloqueados (progresso
        visivel, janela responsiva, Cancelar na aba Grade)."""
        controles = [
            lista_eventos, lista_passos, entrada_horario, entrada_nome,
            check_ativo, combo_modo, spin_janela, combo_tipo,
            combo_pasta, entrada_arquivo, btn_procurar, spin_qtd,
            check_ate, btn_novo_evento, btn_dup_evento, btn_rem_evento,
            btn_salvar_prog, btn_recarregar, btn_modelo, btn_pastas,
            btn_add_passo, btn_subir, btn_descer, btn_dup_passo,
            btn_rem_passo, btn_dias_todos, btn_dias_semana,
            btn_dias_fds] + checks_dias
        for controle in controles:
            try:
                controle.config(
                    state="disabled" if travar else "normal")
            except Exception:
                pass
        if not travar:
            combo_modo.config(state="readonly")
            combo_tipo.config(state="readonly")
            atualizar_campos_passo()

    def _tentar_salvar_agendado():
        intent = _salvar_agendado["intent"]
        if intent is None:
            estado["salvar_agendado"] = False
            return
        if not _janela_viva() or estado["fechar_pendente"]:
            _salvar_agendado["intent"] = None
            estado["salvar_agendado"] = False
            return
        if (intent["tipo"] == "fechar"
                and intent["geracao"] != estado["fechar_geracao"]):
            # "Nao/Cancelar" depois do pedido: nao salva nem fecha
            # por esse caminho - e avisa, nunca some em silencio.
            _salvar_agendado["intent"] = None
            estado["salvar_agendado"] = False
            escrever("Fechar-depois do salvar cancelado pela sua "
                     "resposta (Nao/Cancelar): a janela continua "
                     "aberta e a programacao continua nao salva.")
            status.config(text="Janela aberta; programacao nao salva.")
            return
        if (estado["ocupado"] or estado["dialogos"] > 0
                or estado["dialogos_diferidos"] > 0
                or estado["fechar_dialogo"]
                or estado["fechar_registrado"]
                or estado["fechar_agendado"]):
            janela.after(100, _tentar_salvar_agendado)
            return
        _salvar_agendado["intent"] = None
        estado["salvar_agendado"] = False
        salvar_programacao_gui(intent["continuacao"], intent["tipo"],
                               _geracao=intent["geracao"])

    def salvar_programacao_gui(continuacao=None,
                               continuacao_tipo="gerar",
                               _geracao=None):
        """Salvar fora da thread da GUI, com progresso e cancelar.

        Devolve True se o salvamento COMECOU ou ficou AGENDADO
        (dialogo ainda aberto: comeca quando ele fechar, sem perder
        a intencao em silencio); o resultado chega em
        continuacao(True/False) na thread da janela. Edicao travada
        durante o salvar (nada muda no meio); fechar durante pergunta
        e cancela antes de fechar - nunca abandona em silencio.
        A geracao do fechar e capturada AQUI, no inicio (v1.9):
        "Nao" durante o salvar invalida o fechar-depois.
        """
        if _geracao is None:
            _geracao = estado["fechar_geracao"]
        if estado["ocupado"]:
            return False
        if (estado["dialogos"] > 0 or estado["dialogos_diferidos"] > 0
                or estado["fechar_dialogo"]
                or estado["fechar_registrado"]
                or estado["fechar_agendado"]):
            # Nunca inicia salvar durante o fechar - mas tambem nao
            # perde o pedido: agenda a intencao (fechar manda sobre
            # gerar/direto; clique direto nao apaga gerar/fechar ja
            # agendado) e comeca com a janela estavel.
            intent = _salvar_agendado["intent"]
            if intent is None:
                _salvar_agendado["intent"] = {
                    "continuacao": continuacao,
                    "tipo": continuacao_tipo, "geracao": _geracao}
                estado["salvar_agendado"] = True
                janela.after(100, _tentar_salvar_agendado)
            elif (continuacao_tipo == "fechar"
                    or (continuacao is not None
                        and intent["tipo"] != "fechar")):
                intent.update({"continuacao": continuacao,
                               "tipo": continuacao_tipo,
                               "geracao": _geracao})
            status.config(text="Aguardando o dialogo fechar para "
                               "salvar a programacao...")
            return True
        coletar_evento()
        coletar_passo()
        retrato = copy.deepcopy(prog_estado["prog"])
        estado["ocupado"] = True
        estado["tipo_ocupado"] = "salvar"
        estado["cancelar"] = False
        _travar_edicao(True)
        for nome_botao, b in botoes.items():
            b.config(state="normal" if nome_botao == "cancelar"
                     else "disabled")
        rotulo_pendencia.config(
            text="Salvando programacao... (validando os passos; "
                 "Cancelar na aba Grade e previa)", fg="#555555")
        status.config(text="Salvando programacao...")

        _prog_salvar = {"valor": None, "agendado": False}

        def progresso_salvar(feitos, total, nome):
            # Coalescido igual ao progresso da grade (v1.7): rajada de
            # % dentro do arquivo nao enfileira milhares de after.
            _prog_salvar["valor"] = (feitos, total, nome)
            if _prog_salvar["agendado"]:
                return
            _prog_salvar["agendado"] = True

            def atualizar():
                _prog_salvar["agendado"] = False
                valor = _prog_salvar["valor"]
                if valor is None or not estado["ocupado"]:
                    return
                feitos, total, nome = valor
                barra["maximum"] = max(total, 1)
                barra["value"] = feitos
                status.config(text="Salvando: passo %s/%d - %s"
                              % ("%g" % feitos, total, nome))
                rotulo_pendencia.config(
                    text="Salvando programacao... passo %s/%d"
                    % ("%g" % feitos, total), fg="#555555")
            janela.after(0, atualizar)

        def trabalho():
            try:
                backup, avisos = salvar_programacao(
                    base, retrato, progresso=progresso_salvar,
                    cancelar=lambda: estado["cancelar"])
                resultado = ("ok", backup, avisos)
            except ProgramacaoInvalidaError as erro:
                resultado = ("invalida", erro, None)
            except OperacaoCancelada as erro:
                resultado = ("cancelado", erro, None)
            except OSError as erro:
                # Ex.: programacao.js e uma pasta, sem permissao,
                # disco cheio: janela nomeando, nunca traceback mudo.
                resultado = ("oserror", erro, None)
            except Exception as erro:  # nunca falha em silencio
                resultado = ("oserror", erro, None)
            janela.after(0, lambda: fim(resultado))

        def fim(resultado):
            tipo, dado, avisos = resultado
            _travar_edicao(False)
            sucesso = tipo == "ok"
            if sucesso:
                backup = dado
                prog, _erro, _existe = carregar_programacao(base)
                prog_estado["prog"] = copy.deepcopy(prog)
                prog_estado["sel_evento"] = min(
                    prog_estado["sel_evento"],
                    max(0, len(eventos()) - 1))
                limpar_sujo(
                    "\u2713 Programacao salva em programacao.js"
                    + (" (backup: backups/" + backup.name + ")"
                       if backup else ""))
                escrever("programacao.js SALVO."
                         + ("\nBackup do anterior: backups/"
                            + backup.name if backup else ""))
                for aviso in avisos:
                    escrever("AVISO: " + aviso)
                carregar_editor()
                status.config(text="Programacao salva.")
                if avisos:
                    _dialogo_fim_operacao(
                        lambda: messagebox.showwarning(
                            "Programacao salva com avisos",
                            "programacao.js foi salvo, mas confira:"
                            "\n\n- " + "\n- ".join(avisos)))
            elif tipo == "invalida":
                rotulo_pendencia.config(
                    text="\u25cf Programacao NAO salva: corrija os "
                         "erros e salve de novo.", fg="#b00020")
                escrever("SALVAR PROGRAMACAO RECUSADO:\n- "
                         + "\n- ".join(dado.erros))
                status.config(text="Programacao nao salva (ver "
                                   "registro).")
                _dialogo_fim_operacao(
                    lambda: messagebox.showerror(
                        "Programacao nao salva",
                        "Corrija e salve de novo (nada foi "
                        "gravado):\n\n- " + "\n- ".join(dado.erros)))
            elif tipo == "cancelado":
                rotulo_pendencia.config(
                    text="\u25cf Salvar cancelado: programacao.js "
                         "anterior intacta; alteracoes continuam "
                         "nao salvas.", fg="#b00020")
                escrever("SALVAR CANCELADO: " + str(dado))
                status.config(text="Salvar cancelado.")
            else:
                rotulo_pendencia.config(
                    text="\u25cf Programacao NAO salva (erro ao "
                         "gravar).", fg="#b00020")
                escrever("SALVAR PROGRAMACAO FALHOU: %s" % (dado,))
                status.config(text="Erro ao salvar (ver registro).")
                _dialogo_fim_operacao(
                    lambda: messagebox.showerror(
                        "Programacao nao salva",
                        "Nao deu para gravar programacao.js:\n\n%s"
                        "\n\nConfira a pasta da radio e tente de "
                        "novo." % (dado,)))
            fechar = _fim_operacao()
            if fechar:
                _descartar_continuacoes()
                return
            # X durante o dialogo de fim: agenda a decisao de fechar;
            # a continuacao ESPERA essa decisao (v1.8) em vez de
            # rodar ja - gerar nao comeca durante o "cancelar e
            # fechar?" e fechar-depois respeita o "Nao".
            _fechar_registrado()
            if continuacao is not None:
                # Geracao do INICIO do salvar (v1.9): "Nao" antes
                # deste fim ja subiu a geracao e mata o fechar.
                _enfileirar_continuacao(
                    lambda: continuacao(sucesso), continuacao_tipo,
                    geracao=_geracao)

        threading.Thread(target=trabalho, daemon=True).start()
        return True

    def recarregar_programacao():
        if prog_estado["sujo"]:
            resposta = _perguntar(lambda: messagebox.askyesno(
                "Recarregar", "Descartar as alteracoes nao salvas e "
                "recarregar a programacao do arquivo?"))
            if _fechar_registrado() or not resposta:
                return
        prog, erro, existe = carregar_programacao(base)
        prog_estado["prog"] = copy.deepcopy(prog)
        prog_estado["sel_evento"] = 0
        prog_estado["sel_passo"] = 0
        limpar_sujo("Programacao recarregada de programacao.js."
                    if existe else
                    "Sem programacao.js: modelo 07:05/07:35 carregado "
                    "(salve para gravar).")
        if erro:
            _perguntar(lambda: messagebox.showerror(
                "Programacao", erro))
            escrever("AVISO: " + erro)
            if _fechar_registrado():
                return
        carregar_editor()

    def usar_modelo():
        if prog_estado["sujo"]:
            resposta = _perguntar(lambda: messagebox.askyesno(
                "Modelo", "Substituir a programacao atual pelo modelo "
                "07:05/07:35? (So grava ao clicar em Salvar.)"))
            if _fechar_registrado() or not resposta:
                return
        prog_estado["prog"] = modelo_programacao()
        prog_estado["sel_evento"] = 0
        prog_estado["sel_passo"] = 0
        marcar_sujo()
        carregar_editor()

    def atualizar_pastas():
        combo_pasta.config(values=detectar_pastas(base))
        escrever("Pastas detectadas: " + ", ".join(detectar_pastas(base))
                 + "\n(Pasta nova com MP3: gere a grade.js de novo para "
                   "ela entrar no app.)")

    btn_novo_evento.config(command=novo_evento)
    btn_dup_evento.config(command=duplicar_evento)
    btn_rem_evento.config(command=remover_evento)
    btn_salvar_prog.config(command=salvar_programacao_gui)
    btn_recarregar.config(command=recarregar_programacao)
    btn_modelo.config(command=usar_modelo)
    btn_pastas.config(command=atualizar_pastas)
    btn_add_passo.config(command=adicionar_passo)
    btn_subir.config(command=lambda: mover_passo(-1))
    btn_descer.config(command=lambda: mover_passo(1))
    btn_dup_passo.config(command=duplicar_passo)
    btn_rem_passo.config(command=remover_passo)
    btn_procurar.config(command=procurar_arquivo)
    btn_dias_todos.config(command=lambda: definir_dias(set(range(7))))
    btn_dias_semana.config(command=lambda: definir_dias({1, 2, 3, 4, 5}))
    btn_dias_fds.config(command=lambda: definir_dias({0, 6}))

    def ao_fechar():
        estado["fechar_agendado"] = False
        # X com dialogo modal aberto (gerar/salvar/recarregar/...):
        # registra e processa ao sair do dialogo - nunca abre um
        # segundo dialogo por cima nem perde o fechamento.
        if estado["dialogos"] > 0:
            estado["fechar_registrado"] = True
            return
        estado["fechar_registrado"] = False
        if estado["ocupado"]:
            # Fechar durante Gerar/Resumo/Salvar nunca abandona em
            # silencio: pergunta, cancela e so fecha quando a
            # operacao parar (arquivo antigo ou novo completo,
            # nunca pela metade).
            nomes = {"gerar": "Gerando a grade.js",
                     "resumo": "Lendo o resumo",
                     "salvar": "Salvando a programacao"}
            estado["fechar_dialogo"] = True
            try:
                resposta = _perguntar(lambda: messagebox.askyesno(
                    "Operacao em andamento",
                "%s agora.\n\nCancelar a operacao e fechar quando "
                "ela parar? (O arquivo atual fica como esta ou "
                "completo, nunca pela metade.)\n\n"
                    "Nao = continuar na janela."
                    % nomes.get(estado["tipo_ocupado"], "Operacao")))
            finally:
                estado["fechar_dialogo"] = False
            # Corrida: a operacao pode ter TERMINADO durante o
            # dialogo (laco aninhado). Relê o estado: se ja nao esta
            # ocupado, "Sim" fecha pelo caminho normal abaixo e
            # "Nao" fica - nunca fica fechar_pendente orfao esperando
            # um fim que ja passou. X de novo durante o dialogo
            # tambem vale como Sim.
            if estado["fechar_registrado"]:
                resposta = True
                estado["fechar_registrado"] = False
            if not resposta:
                _invalidar_fechar_pendente()
                return
            if estado["ocupado"]:
                estado["cancelar"] = True
                estado["fechar_pendente"] = True
                _descartar_continuacoes()
                status.config(text="Cancelando para fechar...")
                return
            # terminou durante o dialogo: segue para fechar normal
        if prog_estado["sujo"] and cfg_estado["sujo"]:
            # Os DOIS sujos (v3.2.1): pergunta nomeando os
            # dois e salva os dois sem perda - antes, Sim
            # na programacao fechava e a configuracao
            # suja sumia em silencio.
            estado["fechar_dialogo"] = True
            try:
                resposta_ambos = _perguntar(
                    lambda: messagebox.askyesnocancel(
                        "Programacao e configuracao nao "
                        "salvas",
                        "Salvar a PROGRAMACAO e a "
                        "CONFIGURACAO antes de fechar?\n\n"
                        "Sim = salva as duas e fecha.\n"
                        "Nao = fecha descartando as duas.\n"
                        "Cancelar = continua na janela."))
            finally:
                estado["fechar_dialogo"] = False
            if estado["fechar_registrado"]:
                estado["fechar_registrado"] = False
                if resposta_ambos is None:
                    estado["fechar_agendado"] = True
                    janela.after(0, ao_fechar)
                    return
            if resposta_ambos is None:
                _invalidar_fechar_pendente()
                return
            if not resposta_ambos:
                _destruir_janela()
                return
            if estado["ocupado"]:
                estado["cancelar"] = True
                estado["fechar_pendente"] = True
                _descartar_continuacoes()
                status.config(text="Cancelando para fechar...")
                return

            def _salvar_cfg_e_fechar():
                if salvar_config_gui():
                    _destruir_janela()
                else:
                    status.config(
                        text="Programacao salva; "
                             "configuracao NAO salva - "
                             "janela continua aberta.")
                    escrever(
                        "Fechar interrompido: programacao "
                        "salva, configuracao nao salva "
                        "(ver acima); nada se perdeu.")
            if not salvar_programacao_gui(
                    continuacao=lambda ok:
                        _salvar_cfg_e_fechar() if ok else None,
                    continuacao_tipo="fechar"):
                status.config(
                    text="Salvar nao comecou (operacao em "
                         "andamento); a janela continua "
                         "aberta.")
                escrever("AVISO: salvar programacao+"
                         "configuracao antes de fechar nao "
                         "comecou; a janela continua aberta.")
            return
        if prog_estado["sujo"]:
            estado["fechar_dialogo"] = True
            try:
                resposta = _perguntar(lambda: messagebox.askyesnocancel(
                    "Programacao nao salva",
                    "Salvar a programacao antes de fechar?"))
            finally:
                estado["fechar_dialogo"] = False
            if estado["fechar_registrado"]:
                # X de novo durante a pergunta: nao descarta em
                # silencio - pergunta de novo (Cancelar de novo
                # volta para a janela).
                estado["fechar_registrado"] = False
                if resposta is None:
                    estado["fechar_agendado"] = True
                    janela.after(0, ao_fechar)
                    return
            if resposta is None:
                _invalidar_fechar_pendente()
                return
            if resposta:
                if estado["ocupado"]:
                    # Operacao comecou durante o dialogo: nao salva
                    # por cima; cancela e fecha quando parar.
                    estado["cancelar"] = True
                    estado["fechar_pendente"] = True
                    _descartar_continuacoes()
                    status.config(text="Cancelando para fechar...")
                    return
                if not salvar_programacao_gui(
                        continuacao=lambda ok: _destruir_janela()
                        if ok else None,
                        continuacao_tipo="fechar"):
                    status.config(
                        text="Salvar nao comecou (operacao em "
                             "andamento); a janela continua aberta.")
                    escrever("AVISO: salvar antes de fechar nao "
                             "comecou (operacao em andamento); a "
                             "janela continua aberta.")
                return
        if cfg_estado["sujo"]:
            estado["fechar_dialogo"] = True
            try:
                resposta_cfg = _perguntar(
                    lambda: messagebox.askyesnocancel(
                        "Configuracao nao salva",
                        "Salvar a configuracao antes de "
                        "fechar?"))
            finally:
                estado["fechar_dialogo"] = False
            if estado["fechar_registrado"]:
                estado["fechar_registrado"] = False
                if resposta_cfg is None:
                    estado["fechar_agendado"] = True
                    janela.after(0, ao_fechar)
                    return
            if resposta_cfg is None:
                _invalidar_fechar_pendente()
                return
            if resposta_cfg and not salvar_config_gui():
                return  # invalido: continua na janela
        _destruir_janela()

    janela.protocol("WM_DELETE_WINDOW", ao_fechar)

    if prog_erro:
        # Janela nomeando o erro (fail-closed): a GUI abre com
        # programacao vazia, nunca quebra nem finge que carregou.
        limpar_sujo("AVISO: " + prog_erro)
        escrever("AVISO: " + prog_erro)
        def _avisar_erro_inicial():
            _perguntar(lambda: messagebox.showerror(
                "programacao.js invalido", prog_erro))
            _fechar_registrado()
        janela.after(300, _avisar_erro_inicial)
    elif not prog_existe:
        limpar_sujo("Modelo 07:05/07:35 carregado (ainda sem "
                    "programacao.js): edite e clique em SALVAR "
                    "PROGRAMACAO para gravar.")
    else:
        limpar_sujo("✓ Programacao carregada de programacao.js.")
    carregar_editor()

    escrever("Aba Programacao: eventos por horario com sequencia de "
             "passos. Aba Grade: resumo/gerar/previa. "
             "Passo a passo no PASSO_A_PASSO.txt.")
    rodar(False)  # resumo inicial somente-leitura; nao grava nada

    if _teste is not None:  # gancho de teste (Xvfb): clica de verdade
        janela.after(150, lambda: _teste({
            "janela": janela, "abas": abas,
            "canvas": canvas, "direita": direita, "esquerda": esquerda,
            "rolagem_v": rolagem_v, "rolagem_h": rolagem_h,
            "btn_novo_evento": btn_novo_evento,
            "btn_dup_evento": btn_dup_evento,
            "btn_rem_evento": btn_rem_evento,
            "btn_recarregar": btn_recarregar, "btn_modelo": btn_modelo,
            "btn_pastas": btn_pastas,
            "btn_add_passo": btn_add_passo,
            "btn_salvar_prog": btn_salvar_prog,
            "btn_subir": btn_subir, "btn_descer": btn_descer,
            "btn_dup_passo": btn_dup_passo,
            "btn_rem_passo": btn_rem_passo,
            "lista_eventos": lista_eventos, "lista_passos": lista_passos,
            "var_horario": var_horario, "var_nome": var_nome,
            "var_tipo": var_tipo, "var_pasta": var_pasta,
            "var_arquivo": var_arquivo, "var_qtd": var_qtd,
            "var_ate": var_ate,
            "prog": lambda: copy.deepcopy(prog_estado["prog"]),
            "sujo": lambda: prog_estado["sujo"],
            "botoes": botoes, "barra": barra, "status": status,
            "log": log, "rotulo_pendencia": rotulo_pendencia,
            "estado": lambda: dict(estado),
            "aba_radio": aba_radio,
            "aba_grade_auto": aba_grade_auto,
            "cfg_vars": cfg_vars, "cfg_checks": cfg_checks,
            "cfg_estado": lambda: {
                "sujo": cfg_estado["sujo"],
                "config": copy.deepcopy(
                    cfg_estado["config"]),
                "invalidos": list(
                    cfg_estado.get("invalidos") or []),
                "avisos": list(
                    cfg_estado.get("avisos") or []),
                "erro": cfg_estado.get("erro"),
                "pendencias": [
                    rotulo.cget("text")
                    for rotulo in cfg_rotulos_pendencia],
                "logo_origem": cfg_estado["logo_origem"]},
            "btn_salvar_config": btn_salvar_radio,
            "btn_salvar_config_auto": btn_salvar_auto,
            "btn_recarregar_config": btn_recarregar_radio,
            "btn_padrao_config": btn_padrao_radio,
            "btn_previa_dia": btn_previa_dia,
            "texto_previa": texto_previa,
            "lista_blocos": lista_blocos,
            "lista_insercoes": lista_insercoes,
            "lista_redes": lista_redes,
            "btn_bloco_novo": btn_bloco_novo,
            "btn_bloco_rem": btn_bloco_rem,
            "btn_bloco_aplicar": btn_bloco_aplicar,
            "btn_ins_nova": btn_ins_nova,
            "btn_ins_rem": btn_ins_rem,
            "btn_ins_aplicar": btn_ins_aplicar,
            "vars_bloco_dias": vars_bloco_dias,
            "btn_rede_add": btn_rede_add,
            "btn_rede_rem": btn_rede_rem,
            "btn_logo": btn_logo,
            "escolher_logo_gui": escolher_logo_gui,
            "salvar_config_gui": salvar_config_gui,
            "recarregar_config_gui": recarregar_config_gui,
            "restaurar_padrao_gui": restaurar_padrao_gui,
            "previa_config_gui": previa_config_gui,
            "cfg_coletar": cfg_coletar,
            "rodar": rodar, "ao_fechar": ao_fechar,
            "salvar_gui": salvar_programacao_gui,
            "cancelar_operacao": cancelar_operacao,
        }))
    janela.mainloop()

def main(argv=None):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass
    parser = argparse.ArgumentParser(
        description="Monta a grade.js da Radio GitHub Automatica %s."
                    % VERSAO)
    # Uma operacao por vez: segunda opcao e ERRO nomeado (rc=2),
    # nunca ignorada em silencio.
    operacao = parser.add_mutually_exclusive_group()
    operacao.add_argument("--gerar", action="store_true",
                          help="varre as pastas e grava grade.js (com backup)")
    operacao.add_argument("--resumo", action="store_true",
                          help="so mostra o resumo, sem gravar nada")
    operacao.add_argument("--validar-programacao", action="store_true",
                          help="valida programacao.js e mostra a linha do dia")
    parser.add_argument("--base", default=None,
                        help="pasta da radio (padrao: pasta deste arquivo)")
    args = parser.parse_args(argv)
    base = Path(args.base).resolve() if args.base else Path(__file__).resolve().parent
    if not base.is_dir():
        print("Pasta nao encontrada: %s" % _nome_seguro(base))
        return 2

    def conferir_programacao():
        """0 = programacao valida (avisos impressos); 2 = invalida.

        Evento inativo quebrado e aviso, nao invalida. Usado por
        --gerar/--resumo: programacao invalida sai com rc != 0,
        nunca sucesso silencioso.
        """
        prog, erro_prog, _existe = carregar_programacao(base)
        if erro_prog:
            print("PROGRAMACAO INVALIDA: " + _nome_seguro(erro_prog))
            return prog, 2
        erros, avisos = validar_programacao(prog, base)
        for aviso in avisos:
            print("AVISO: " + _curto(aviso, 600))
        if erros:
            print("PROGRAMACAO INVALIDA:")
            for e in erros:
                print("  - " + _curto(e, 600))
            return prog, 2
        return prog, 0

    if args.validar_programacao:
        prog, erro, existe = carregar_programacao(base)
        if erro:
            print("ERRO: " + _nome_seguro(erro))
            return 2
        if not existe:
            print("Sem programacao.js: vale o modelo 07:05/07:35 "
                  "(salve na GUI para gravar).")
        try:
            grade, resumo = varrer(base)
        except (OSError, UnicodeEncodeError) as erro:
            print("ERRO ao ler as pastas: %s" % _nome_seguro(erro))
            return 2
        print(texto_programacao(prog, grade))
        erros, avisos = validar_programacao(prog, base)
        for aviso in avisos:
            print("AVISO: " + _curto(aviso, 600))
        if erros:
            print("\nPROGRAMACAO INVALIDA:")
            for e in erros:
                print("  - " + _curto(e, 600))
            return 2
        print("\nProgramacao valida.")
        return 0
    if args.gerar:
        # v3.0.1: valida a programacao ANTES de varrer os MP3 e
        # gerar. Programacao invalida recusa sem tocar na grade
        # anterior (fail-closed) e o robo do GitHub nao commita
        # grade de programacao quebrada; tambem encurta a janela
        # do Actions (uma varredura completa so, a do gerar).
        prog, rc_prog = conferir_programacao()
        if rc_prog:
            print("\nGERACAO RECUSADA: programacao invalida "
                  "(ver acima); grade.js anterior nao foi alterada.")
            return rc_prog
        try:
            grade, resumo, backup = gerar_grade(
                base, progresso=lambda f, t, n: print(
                    "Lendo %d/%d: %s" % (f, t, _nome_seguro(n))))
        except GradeVaziaError as erro:
            if erro.resumo is not None:
                print(texto_resumo(erro.resumo))
            print("\nGERACAO RECUSADA: " + str(erro))
            return 2
        except (OSError, UnicodeEncodeError) as erro:
            print("\nGERACAO FALHOU (nada garantido gravado): %s"
                  % _nome_seguro(erro))
            return 2
        print(texto_resumo(resumo, prog, grade))
        if resumo.get("grade_sem_mudanca"):
            print("\ngrade.js SEM MUDANCA (ja estava atual; nada "
                  "gravado, sem diff para o GitHub).")
        else:
            print("\ngrade.js GERADO em %s"
                  % _nome_seguro(base / "grade.js"))
        if backup:
            print("Backup do anterior: backups/" + backup.name)
        return 0
    if args.resumo:
        try:
            grade, resumo = varrer(
                base, progresso=lambda f, t, n: print(
                    "Lendo %d/%d: %s" % (f, t, _nome_seguro(n))))
        except (OSError, UnicodeEncodeError) as erro:
            print("ERRO ao ler as pastas: %s" % _nome_seguro(erro))
            return 2
        prog, rc_prog = conferir_programacao()
        print(texto_resumo(resumo, prog, grade))
        print("\n(Resumo: nada foi gravado.)")
        return 0 if resumo["total_musicas"] and not rc_prog else 2
    try:
        abrir_gui(base)
    except ImportError:
        print("Tkinter nao disponivel. Use --resumo ou --gerar.")
        return 2
    except Exception as erro:  # janela nao abriu: nomeia, sem traceback
        print("Nao deu para abrir a janela: %s. "
              "Use --resumo ou --gerar." % erro)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
