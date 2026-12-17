# 🔐 Max Mara × Google Cloud — ADK Escape Room

Benvenuti! Tutto il Capstone Project (Setup guidato con comandi copiabili, scelta tra le **3 sfide Max Mara**, **6 Stanze progressive bloccate** fino a **Firestore**, `adk eval`, **Agent Runtime / Cloud Run** e **Gemini Enterprise**, e **Aiuti opzionali senza spoiler**) vive in un'unica Web App:

## 👉 [Apri la Web App dell'Escape Room Live](https://mauripsale.github.io/maxmara-gemini-platform-student/)

*(Non devi saltare tra file Markdown e pagine web: dalla Web App qui sopra scegli la tua sfida, copi i comandi di setup e avanzi una Stanza alla volta!)*

---

### Le 3 Sfide Capstone (Zero Spoiler)
1. **🛍️ Porta 1 — Luxury E-commerce & Clienteling** (`hackathon/track1_ecommerce/`): Concierge digitale FW26 per clienti VIP, catalogo e stock in boutique senza allucinazioni, preferenze cliente, regole a codice sui resi ad alto valore, Workflow Multi-Agente e A2A.
2. **🛡️ Porta 2 — Cybersecurity Difensiva: Indirect Injection Auditor** (`hackathon/track2_cybersecurity_redteam/`): Laboratorio Red Team per agenti autonomi, Honeypot Tools sicuri, Scorecard automatica Prima vs Dopo, difese a codice senza toccare il prompt e Black-Box A2A.
3. **📊 Porta 3 — Corporate BI Self-Learning Agent** (`hackathon/track3_bi_self_learning/`): BI Concierge per KPI e datasource Tableau che riconosce dati obsoleti, coinvolge gli esperti umani in modo asincrono, blocca falsi esperti (anti-poisoning) e separa Concierge e Knowledge Steward via A2A.

---

### Setup Rapido da Terminale (già incluso con tasto "Copia" nella Web App)
```bash
git clone https://github.com/mauripsale/maxmara-gemini-platform-student.git
cd maxmara-gemini-platform-student
uv venv && source .venv/bin/activate
uv pip install "google-adk[a2a,eval]" uvicorn google-cloud-firestore
```
> **Modello ADK:** `gemini-3.8-flash` (usa `GOOGLE_CLOUD_LOCATION="global"` per Vertex AI e `--region="us-central1"` per Cloud Run / Agent Runtime) · **Regola d'oro:** lancia `adk web` sempre dalla cartella genitore del tuo agente (es. dentro `hackathon/track1_ecommerce/`).

### Risorse
- 🎬 [Slide Live dell'Escape Room (13 Slide Step-by-Step — HTML Proiettabile)](https://mauripsale.github.io/maxmara-gemini-platform-student/slides/escape_room_slides.html) · [PPTX / Google Slides](./slides/MaxMara_ADK_Escape_Room_Slides.pptx)
- 🚀 [Atto II — Master Edition (Stanze 7–10: RAG Engine, Memory Bank, SPIFFE, Gateway, GEPA)](https://mauripsale.github.io/maxmara-gemini-platform-student/hackathon/atto_ii.html)
- 📘 [Manuale Tecnico ADK (14 Topic — HTML Live)](https://mauripsale.github.io/maxmara-gemini-platform-student/hackathon/MANUALE_CAPSTONE_ADK_MAXMARA.html)
- 🌐 [Corso *ADK From Zero to Hero*](https://mauripsale.github.io/doc-adk-training/)
- 📊 Slide complete del Corso Gemini Platform: [`slides/MaxMara_Gemini_Platform_Zero_to_Hero.pptx`](./slides/MaxMara_Gemini_Platform_Zero_to_Hero.pptx)
