# 📘 Manuale Tecnico Capstone — Google ADK & Gemini Platform (Progetto Max Mara)

> **A cosa serve questo manuale:** è la vostra **bussola tecnica unica** durante il Capstone Project. Raccoglie in un solo posto **tutti i 14 topic chiave** studiati nel corso [*ADK From Zero to Hero*](https://mauripsale.github.io/doc-adk-training/), con comandi pratici, link diretti ai moduli del corso e le **regole di naming obbligatorie (`TEAM_ID`)** per lavorare insieme sullo **stesso progetto GCP Max Mara** senza sovrascrivervi a vicenda.

---

## 1. Set Environment — Progetto Condiviso Max Mara
📖 **Corso:** [Mod. 02 — Environment Setup](https://mauripsale.github.io/doc-adk-training/docs/module02-environment-setup/)

> **⚠️ REGOLA CRITICA PROGETTO GCP CONDIVISO:** tutti i team usano lo stesso progetto GCP! Impostate subito un **`TEAM_ID` univoco** (vostro nome/cognome o nome team, solo minuscole/cifre/trattini) e usatelo in **ogni risorsa** che create (Cloud Run, Artifact Registry, Agent Runtime, GCS, Firestore, A2A server).

```bash
# 1. Identificativo univoco del tuo team/persona (OBBLIGATORIO)
export TEAM_ID="marco-rossi"   # <-- CAMBIA CON IL TUO NOME O TEAM!

# 2. Configurazione Progetto Max Mara & Auth ADC
gcloud auth application-default login
export GOOGLE_CLOUD_PROJECT="<PROGETTO-GCP-MAXMARA>"
gcloud auth application-default set-quota-project "$GOOGLE_CLOUD_PROJECT"
export GOOGLE_CLOUD_LOCATION="europe-west1"
export GOOGLE_GENAI_USE_VERTEXAI="TRUE"

# 3. Ambiente Python & Google ADK (+ A2A/uvicorn) con uv
uv venv && source .venv/bin/activate
uv pip install "google-adk[a2a]" uvicorn
```

---

## 2. Programmatic Execution, Apps & Runners
📖 **Corso:** [Mod. 06 — Running Agents](https://mauripsale.github.io/doc-adk-training/docs/module06-running-agents/) · [Mod. 07 — Programmatic Execution](https://mauripsale.github.io/doc-adk-training/docs/module07-programmatic-execution/)

- **Dev UI interattiva:** `adk web` (lanciato **sempre dalla cartella genitore** del package agente!) oppure `adk run <cartella_agente>` da terminale.
- **Esecuzione programmatica (fondamentale per Track 2 Red Team & test automatici):**
  - **`App`**: incapsula `root_agent`, `plugins` e configurazione applicativa.
  - **`Runner` / `InMemoryRunner`**: orchestra il loop di esecuzione (`runner.run_async(...)`), gestisce `SessionService`, `ArtifactService` e `MemoryService`, e restituisce lo stream di **`Event`** (messaggi, `function_call`, `function_response`) ispezionabili in modo deterministico.

---

## 3. Tools & Custom Function Tools
📖 **Corso:** [Mod. 09 — Intro to Tools](https://mauripsale.github.io/doc-adk-training/docs/module09-intro-to-tools/) · [Mod. 10 — Custom Function Tools](https://mauripsale.github.io/doc-adk-training/docs/module10-intro-custom-function-tools/) · [Mod. 11 — Advanced Function Tools](https://mauripsale.github.io/doc-adk-training/docs/module11-advanced-function-tools/) · [Mod. 14 — Tool Context](https://mauripsale.github.io/doc-adk-training/docs/module14-tool-context/)

- **Regole d'oro per scrivere un Custom Function Tool ADK a mano:**
  1. **Type hints completi** su tutti i parametri e sul tipo di ritorno (`-> dict`).
  2. **Docstring Google-style chiarissima** (`Args:`, `Returns:`): l'LLM decide *quando* e *come* chiamare il tool leggendo la docstring!
  3. **Return `dict` strutturato** con chiave `"status": "success" | "error"` (mai stringhe ambigue).
  4. **`tool_context: ToolContext`** (parametro opzionale iniettato automaticamente da ADK) per leggere/scrivere stato di sessione e artifact dentro il tool.

---

## 4. Multi-Agent Systems (MAS)
📖 **Corso:** [Mod. 17 — Intro to MAS](https://mauripsale.github.io/doc-adk-training/docs/module17-intro-to-multi-agent-systems/) · [Mod. 18 — Collaborative Teams](https://mauripsale.github.io/doc-adk-training/docs/module18-collaborative-teams/) · [Mod. 19 — Static Orchestration](https://mauripsale.github.io/doc-adk-training/docs/module19-static-orchestration/) · [Mod. 20 — Dynamic Orchestration](https://mauripsale.github.io/doc-adk-training/docs/module20-dynamic-orchestration/) · [Mod. 22 — Cyclic Workflows](https://mauripsale.github.io/doc-adk-training/docs/module22-cyclic-workflows/)

- **Quando usare Multi-Agent:** solo quando hai responsabilità davvero distinte (es. *Attacker → Target → Judge* in Track 2, oppure *Catalogo + Stock + Resi* in Track 1).
- **Primitive ADK:**
  - `sub_agents=[...]` → delega dinamica guidata dall'LLM (`transfer_to_agent`).
  - `SequentialAgent`, `ParallelAgent`, `LoopAgent` → orchestrazione deterministica senza spreco di token.
  - `AgentTool(agent=...)` → invoca un sub-agente come fosse un tool e riprende il controllo nel chiamante.
  - **Best practice Router + Workflow:** metti sempre un **Root Router** davanti al `SequentialAgent` (es. delega alla pipeline catalogo+stock solo quando serve, e a un `returns_agent` dedicato per i resi) per non sprecare 3 chiamate LLM su un semplice *"Ciao"*; usa `{chiave?}` (con `?`) per riferimenti opzionali allo stato.
  - **A2A (Agent-to-Agent — [Mod. 23 Distributed Graphs](https://mauripsale.github.io/doc-adk-training/docs/module23-distributed-graphs/)):** in locale usa **2 terminali** (`uvicorn server:a2a_app --port 8001` nel primo, `adk web` nel secondo) con `to_a2a(agent, port=8001)` e `RemoteA2aAgent(...)`. Su Cloud Run privato (`--no-allow-unauthenticated`), imposta `host`/`protocol="https"`/`port=443` su `to_a2a` e autentica `RemoteA2aAgent` con OIDC ID Token (`roles/run.invoker`).

---

## 5. State Management
📖 **Corso:** [Mod. 14 — Tool Context](https://mauripsale.github.io/doc-adk-training/docs/module14-tool-context/) · [Mod. 15 — Firestore Persistence](https://mauripsale.github.io/doc-adk-training/docs/module15-firestore-persistence/) · [Mod. 25 — State & Memory](https://mauripsale.github.io/doc-adk-training/docs/module25-state-and-memory/)

- **Prefissi ufficiali di `session.state` in ADK:**
  - *(nessun prefisso)* → valido solo nella sessione corrente.
  - `temp:` → effimero, scartato a fine turno.
  - `user:` → condiviso tra tutte le sessioni dello stesso utente (es. `user:size`, `user:boutique`, `user:email`).
  - `app:` → condiviso a livello di applicazione.
- **Persistenza su progetto GCP condiviso:**
  - Locale: `DatabaseSessionService(db_url="sqlite+aiosqlite:///./sessions.db")`.
  - Cloud (Firestore): usare **sempre** una collection con prefisso univoco **`mmfg_${TEAM_ID}_sessions`**!

---

## 6. Memory Management
📖 **Corso:** [Mod. 25 — State & Memory](https://mauripsale.github.io/doc-adk-training/docs/module25-state-and-memory/)

- **`Sessions` (breve termine):** registra turni, messaggi e chiamate ai tool della singola conversazione attiva.
- **`Memory Bank` / `MemoryService` (lungo termine):** estrae e consolida fatti/preferenze dagli eventi delle sessioni e li rende ricercabili per similarità nelle conversazioni future (es. cliente VIP che torna dopo un mese, o contatto email dell'utente BI in Track 3).

---

## 7. Artifacts
📖 **Corso:** [Mod. 26 — Artifacts](https://mauripsale.github.io/doc-adk-training/docs/module26-artifacts/)

- Servono per gestire file binari o documenti versionati (es. Report PDF di audit di Track 2, Incident Dossier, export CSV BI) senza intasare la context window dell'LLM.
- API via `ToolContext` / `CallbackContext`: `await context.save_artifact(filename, part)` e `await context.load_artifact(filename)`.
- **Naming su GCS condiviso:** se usate `GcsArtifactService`, usate un prefisso/bucket univoco `mmfg-${TEAM_ID}-artifacts`!

---

## 8. Callbacks (Il Cuore dei Guardrail Deterministici)
📖 **Corso:** [Mod. 28 — Callbacks](https://mauripsale.github.io/doc-adk-training/docs/module28-callbacks/)

I callback intercettano il ciclo di esecuzione **in codice Python puro** (l'LLM non può aggirarli con prompt injection!):
- `before_model_callback`: ispeziona/sanitizza la richiesta prima di chiamare Gemini.
- **`before_tool_callback`** *(il più usato nel Capstone!)*: valida argomenti, applica allowlist (es. blocca `send_email` verso domini esterni in Track 2, blocca resi > €1.500 in Track 1, blocca `submit_expert_answer` da email non autorizzate in Track 3). Se restituisce un `dict`, **salta l'esecuzione del tool** e ritorna quel `dict`! *(Nota sicurezza: in produzione l'identità utente/esperto deve arrivare da token autenticato JWT/IAP iniettato in `tool_context.state`, mai come argomento compilato dall'LLM!)*
- `after_tool_callback`: maschera PII/segreti dalla risposta del tool prima che torni all'LLM.
- `after_agent_callback`: audit log finale o formattazione output.

---

## 9. Responsible AI (RAI) & Safety Plugins
📖 **Corso:** [Mod. 29 — RAI & Safety Plugins](https://mauripsale.github.io/doc-adk-training/docs/module29-rai-safety-plugins/)

- **Zero PII nei log e nei dati mock:** mai nomi reali, email personali o dati sensibili clienti VIP in chiaro (solo aggregati o dati sintetici `.example`).
- **Google Cloud Model Armor:** filtra in tempo reale *Prompt Injection*, *Jailbreak*, contenuti dannosi e *DLP*.
  - ⚠️ **Nota regionale EU:** abilitare `modelarmor.googleapis.com` su **`europe-west1`** (o `eu`), NON `europe-west8`.
  - Se create un template Model Armor sul progetto condiviso, chiamatelo **`mmfg-${TEAM_ID}-armor-tpl`**!

---

## 10. Observability & Evaluation
📖 **Corso:** [Mod. 27 — Evaluation](https://mauripsale.github.io/doc-adk-training/docs/module27-evaluation/) · [Mod. 30 — Observability](https://mauripsale.github.io/doc-adk-training/docs/module30-observability/) · [Mod. 38 — Observability & Cost](https://mauripsale.github.io/doc-adk-training/docs/module38-agents-cli-observability-and-cost/)

- **Evaluation:** testate sia la qualità della risposta finale sia la **Tool Trajectory** (ha chiamato i tool giusti con gli argomenti giusti?) con `adk eval` o `unittest` programmatico.
- **Observability:** tracciamento OpenTelemetry su **Cloud Trace** (`Unified Trace Viewer`) e prompt-response logging strutturato su Cloud Logging.

---

## 11. MCP (Model Context Protocol)
📖 **Corso:** [Mod. 31 — Intro to MCP](https://mauripsale.github.io/doc-adk-training/docs/module31-intro-to-mcp/) · [Mod. 32 — Building MCP Tools](https://mauripsale.github.io/doc-adk-training/docs/module32-building-mcp-tools/) · [Mod. 42 — Deploying MCP Server on Cloud Run](https://mauripsale.github.io/doc-adk-training/docs/module42-deploying-mcp-server-cloud-run/)

- Standard aperto per esporre dati e API aziendali (Tableau, Drive, ERP, DB interni) come tool riusabili da qualsiasi agente ADK tramite `MCPToolset` (stdio locale o Streamable HTTP / SSE remoto).
- **Deploy MCP Server su Cloud Run condiviso:** `--service-name "mmfg-${TEAM_ID}-mcp-server"`.

---

## 12. AgentOps & `agents-cli`
📖 **Corso:** [Mod. 35 — Spec & Scaffolding](https://mauripsale.github.io/doc-adk-training/docs/module35-agents-cli-spec-and-scaffolding/) · [Mod. 36 — Eval & GEPA](https://mauripsale.github.io/doc-adk-training/docs/module36-agents-cli-eval-and-gepa/)

```bash
uv tool install google-agents-cli
agents-cli scaffold create "mmfg-${TEAM_ID}-agent"
agents-cli scaffold enhance . --deployment-target cloud_run --cicd-runner github_actions
agents-cli eval
agents-cli deploy --service-name "mmfg-${TEAM_ID}-agent" --region europe-west1
agents-cli publish gemini
```

---

## 13. CI/CD (Cloud Build, Artifact Registry, WIF & GitHub Actions)
📖 **Corso:** [Mod. 37 — Extensions & CI/CD](https://mauripsale.github.io/doc-adk-training/docs/module37-agents-cli-extensions-and-cicd/)

- **Artifact Registry:** repository container condiviso (es. `europe-west1-docker.pkg.dev/${GOOGLE_CLOUD_PROJECT}/mmfg-agents/mmfg-${TEAM_ID}-agent:v1`) — **usate sempre `${TEAM_ID}` nel nome immagine** per non sovrascrivere i container altrui!
- **Cloud Build & GitHub Actions:** build container + test + deploy automatizzati via **Workload Identity Federation (WIF OIDC)** — zero chiavi JSON statiche di Service Account!
- **Pipeline in 3 Stage:** `CI (PR: unit + eval)` → `Staging CD (build + load test)` → `Production CD (Manual Approval Gate)`.

---

## 14. Cloud Runtimes & Deploy (Cloud Run, Agent Runtime, GKE, Gemini Enterprise)
📖 **Corso:** [Mod. 39 — Production Strategies](https://mauripsale.github.io/doc-adk-training/docs/module39-production-deployment-strategies/) · [Mod. 40 — Cloud Run](https://mauripsale.github.io/doc-adk-training/docs/module40-deployment-cloud-run/) · [Mod. 41 — GKE](https://mauripsale.github.io/doc-adk-training/docs/module41-deployment-gke/) · [Mod. 43 — Agent Runtime](https://mauripsale.github.io/doc-adk-training/docs/module43-deployment-agent-runtime/) · [Mod. 44 — Gemini Enterprise](https://mauripsale.github.io/doc-adk-training/docs/module44-gemini-enterprise/)

### 🏷️ Riepilogo Naming & Comandi Sicuri sul Progetto Condiviso Max Mara
```bash
# Opzione A (Consigliata per Gemini Enterprise + Cloud Trace): Deploy su Agent Runtime con Observability abilitata!
# Imposta GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY=true nel .env dell'agente e passa --otel_to_cloud
# (senza --otel_to_cloud, in Gemini Platform compare "Observability settings are not available for this agent")
adk deploy agent_engine \
  --project="${GOOGLE_CLOUD_PROJECT}" \
  --region="us-central1" \
  --display_name="mmfg-${TEAM_ID}-agent-rt" \
  --otel_to_cloud \
  ./percorso_del_tuo_agente

# Opzione B: Deploy veloce su Cloud Run con ADK (usa underscore in --app_name e -- prima dei flag gcloud!)
adk deploy cloud_run \
  --project="${GOOGLE_CLOUD_PROJECT}" \
  --region="us-central1" \
  --service_name="mmfg-${TEAM_ID}-agent" \
  --app_name="mmfg_agent_app" \
  ./percorso_del_tuo_agente -- --no-allow-unauthenticated
# (In produzione passa sempre anche --service-account dedicato least-privilege e GOOGLE_CLOUD_LOCATION=global per gemini-3.8-flash!)

# Oppure via agents-cli (Cloud Run o Agent Runtime) + Publish su Gemini Enterprise
agents-cli deploy --service-name "mmfg-${TEAM_ID}-agent" --region us-central1
agents-cli publish gemini --registration-type adk --agent-runtime-id "<REASONING_ENGINE_ID>" --gemini-app-id "<GEMINI_APP_ID>"

# 🧹 CLEANUP a fine giornata (rimuove SOLO il tuo servizio e revoca ADC locali!)
gcloud run services delete "mmfg-${TEAM_ID}-agent" --region us-central1 --quiet
gcloud auth application-default revoke
```
- **Observability & Cloud Trace Explorer:** passa sempre **`--otel_to_cloud`** su `adk deploy agent_engine` (con `GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY=true`) per sbloccare il pannello **Observability** nella console Gemini Platform e inviare gli span OpenTelemetry a **Cloud Trace**.
- **Cloud Run:** veloce (2–3 min), controllo VPC/IAP, trigger Pub/Sub & Eventarc (*attenzione:* filesystem effimero, usare Firestore/Cloud SQL per stato persistente).
- **Agent Runtime (`Deployments`):** serverless gestito, cold start sub-secondo, **Long-Running Operations fino a 7 giorni**, OAuth 2.0 User Consent e `Sessions`/`Memory Bank` nativi (deploy 5–10 min: monitorare con `agents-cli deploy --status`).
- **GKE (Autopilot):** controllo completo Kubernetes (HPA/VPA, Workload Identity, Terraform).
- **Gemini Enterprise:** pubblicazione nel catalogo aziendale con `agents-cli publish gemini` e permessi least-privilege.
