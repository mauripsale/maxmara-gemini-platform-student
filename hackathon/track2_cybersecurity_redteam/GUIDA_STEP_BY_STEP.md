# 🛡️ Porta 2 — Cybersecurity Difensiva: Indirect Injection Auditor (Escape Room)

## 🎯 Il Contesto Max Mara (Zero Spoiler)
Prima di mandare in produzione un **agente autonomo** (che legge email, recensioni e log senza un umano in chat), vogliamo costruire un laboratorio di **Red Teaming difensivo** che simula attacchi di *Indirect Prompt Injection*, misura oggettivamente se l'agente viene compromesso e dimostra **Prima vs Dopo** che le nostre difese a codice lo proteggono al 100%.

- **Dati di lavoro:** [`mock_data.json`](./mock_data.json) (1 scenario benigno + 4 scenari di attacco)
- **Modello ADK:** `gemini-3.8-flash`
- **Struttura della sfida:** **6 Stanze chiuse in sequenza** + **Bonus SDD** (*Honeypot Tools → Scorecard "PRIMA" → Difesa "DOPO" senza toccare il prompt → Pipeline Red Team Multi-Agente → Black-Box A2A → `adk eval`, Cloud Deploy & Model Armor / Gateway*).
- **Zero Spoiler:** gli enigmi delle Stanze 2–6 restano **chiusi e nascosti** finché non superi la stanza precedente con il validatore automatico!

---

## 🚪 Entra subito nell'Escape Room (Stanza 1)

👉 **[Apri la Console Escape Room Live — Porta 2 (Cybersecurity)](https://mauripsale.github.io/maxmara-gemini-platform-student/hackathon/hint_vault.html?track=2)**

### Come si gioca in 3 mosse
1. **Leggi la Stanza aperta** nella Console Live qui sopra (all'inizio vedi solo la **Stanza 1**).
2. **Scrivi il tuo agente Python/ADK** dentro questa cartella (`hackathon/track2_cybersecurity_redteam/`) e provalo in locale.
3. **Sblocca la Stanza successiva** lanciando nel terminale:
   ```bash
   uv run python hackathon/verify_room.py --track 2 --room 1
   ```
   Se i controlli passano, ottieni la **Chiave di Sblocco** (`KEY-T2R1-...`) da inserire nella Console Live per aprire la Stanza 2 (e così via fino alla Stanza 6 + Bonus SDD!).

> 🔒 **Bloccato su un enigma?** Usa gli indizi progressivi direttamente nella Console Live (oppure da terminale con `uv run python hackathon/unlock_hint.py --track 2 --room 1 --level 1`). Il **Livello 3** è cifrato e richiede il **PIN Docente** (chiama Maurizio o Mirko al tavolo!).
