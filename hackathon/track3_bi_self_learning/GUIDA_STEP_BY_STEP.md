# 📊 Porta 3 — Corporate BI Self-Learning Agent (Escape Room)

## 🎯 Il Contesto Max Mara (Zero Spoiler)
In Corporate BI arrivano continuamente domande su KPI, formule di calcolo e datasource Tableau/DWH. Vogliamo costruire un **BI Concierge che sa di non sapere**: risponde subito quando il dato è aggiornato, riconosce quando manca o è obsoleto, coinvolge gli esperti umani in modo asincrono, **impara in sicurezza** (bloccando falsi esperti!) e la volta successiva risponde da solo.

- **Dati di lavoro:** [`mock_data.json`](./mock_data.json)
- **Modello ADK:** `gemini-3.8-flash`
- **Struttura della sfida:** **6 Stanze chiuse in sequenza** + **Bonus SDD** (*KB Consapevole → Ponte Asincrono con gli Esperti → Difesa Anti-Poisoning → Workflow BI Multi-Agente → Concierge + Steward via A2A → `adk eval`, Cloud Deploy & Agent Gateway*).
- **Zero Spoiler:** gli enigmi delle Stanze 2–6 restano **chiusi e nascosti** finché non superi la stanza precedente con il validatore automatico!

---

## 🚪 Entra subito nell'Escape Room (Stanza 1)

👉 **[Apri la Console Escape Room Live — Porta 3 (Corporate BI)](https://mauripsale.github.io/maxmara-gemini-platform-student/hackathon/hint_vault.html?track=3)**

### Come si gioca in 3 mosse
1. **Leggi la Stanza aperta** nella Console Live qui sopra (all'inizio vedi solo la **Stanza 1**).
2. **Scrivi il tuo agente Python/ADK** dentro questa cartella (`hackathon/track3_bi_self_learning/`) e provalo con `adk web` (dalla cartella genitore!).
3. **Sblocca la Stanza successiva** lanciando nel terminale:
   ```bash
   uv run python hackathon/verify_room.py --track 3 --room 1
   ```
   Se i controlli passano, ottieni la **Chiave di Sblocco** (`KEY-T3R1-...`) da inserire nella Console Live per aprire la Stanza 2 (e così via fino alla Stanza 6 + Bonus SDD!).

> 🔒 **Bloccato su un enigma?** Usa gli indizi progressivi direttamente nella Console Live (oppure da terminale con `uv run python hackathon/unlock_hint.py --track 3 --room 1 --level 1`). Il **Livello 3** è cifrato e richiede il **PIN Docente** (chiama Maurizio o Mirko al tavolo!).
