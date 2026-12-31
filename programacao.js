/* programacao.js - Eventos programados da Radio GitHub
 * Automatica v3.2.2.
 * Editado pelo Montar_Programacao.pyw v3.2.2
 * (aba Programacao); salvar
 * na ferramenta regrava este arquivo com backup em backups/.
 * Sem eventos, vale so a grade automatica (blocos do config.js).
 * Passo hora-certa fala o minuto exato (07:05 -> hora-certa/0705.mp3).
 * Regras de sequencia/colisao/preenchimento no MANUAL.txt. */
window.RADIO_PROGRAMACAO = {
 "eventos": [
  {
   "horario": "07:05",
   "nome": "Acorda (exemplo)",
   "dias": [
    0,
    1,
    2,
    3,
    4,
    5,
    6
   ],
   "ativo": true,
   "inicioModo": "cortar",
   "janelaSegundos": 180,
   "passos": [
    {
     "tipo": "pasta",
     "pasta": "vinhetas/padrao",
     "quantidade": 1
    },
    {
     "tipo": "sinal",
     "quantidade": 1
    },
    {
     "tipo": "hora-certa",
     "quantidade": 1
    },
    {
     "tipo": "pasta",
     "pasta": "musicas/manha",
     "quantidade": 1
    },
    {
     "tipo": "vinheta",
     "quantidade": 1
    },
    {
     "tipo": "pasta",
     "pasta": "musicas/manha",
     "ateProximoEvento": true
    }
   ]
  },
  {
   "horario": "07:35",
   "nome": "Comerciais (exemplo)",
   "dias": [
    0,
    1,
    2,
    3,
    4,
    5,
    6
   ],
   "ativo": true,
   "inicioModo": "cortar",
   "janelaSegundos": 180,
   "passos": [
    {
     "tipo": "comercial",
     "quantidade": 2
    }
   ]
  }
 ]
};
if (typeof module !== "undefined" && module.exports) module.exports = window.RADIO_PROGRAMACAO;
