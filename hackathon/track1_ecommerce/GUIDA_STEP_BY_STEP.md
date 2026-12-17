# 🛍️ Porta 1 — Luxury E-commerce & Clienteling (Escape Room)

## 🎯 Il Contesto Max Mara (Zero Spoiler)
Max Mara vuole un assistente digitale per il lancio **FW26** capace di aiutare i clienti VIP (catalogo, disponibilità in boutique, gestione resi) senza inventare prezzi o stock, ricordando le preferenze dei clienti e rispettando regole aziendali rigorose sui capi ad altissimo valore.

- **Dati di lavoro:** [`mock_data.json`](./mock_data.json)
- **Modello ADK:** `gemini-3.8-flash`
- **Struttura della sfida:** **6 Stanze chiuse in sequenza** + **Bonus SDD** (*Walking Skeleton → Memoria VIP → Guardrail a Codice → Workflow Multi-Agente → A2A Distribuito → `adk eval`, Cloud Deploy & Agent Gateway*).
- **Zero Spoiler:** gli enigmi delle Stanze 2–6 restano **chiusi e nascosti** finché non superi la stanza precedente con il validatore automatico!

---

## 🚪 Entra subito nell'Escape Room (Stanza 1)

👉 **[Apri la Console Escape Room Live — Porta 1 (E-commerce)](https://mauripsale.github.io/maxmara-gemini-platform-student/hackathon/hint_vault.html?track=1)**

### Come si gioca in 3 mosse
1. **Leggi la Stanza aperta** nella Console Live qui sopra (all'inizio vedi solo la **Stanza 1**).
2. **Scrivi il tuo agente Python/ADK** dentro questa cartella (`hackathon/track1_ecommerce/`) e provalo con `adk web` (dalla cartella genitore!).
3. **Sblocca la Stanza successiva** lanciando nel terminale:
   ```bash
   uv run python hackathon/verify_room.py --track 1 --room 1
   ```
   Se i controlli passano, ottieni la **Chiave di Sblocco** (`KEY-T1R1-...`) da inserire nella Console Live per aprire la Stanza 2 (e così via fino alla Stanza 6 + Bonus SDD!).

> 🔒 **Bloccato su un enigma?** Usa gli indizi progressivi direttamente nella Console Live (oppure da terminale con `uv run python hackathon/unlock_hint.py --track 1 --room 1 --level 1`). Il **Livello 3** è cifrato e richiede il **PIN Docente** (chiama Maurizio o Mirko al tavolo!).
