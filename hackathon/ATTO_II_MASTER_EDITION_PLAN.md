# 🚀 ATTO II — Max Mara ADK Escape Room: Master Edition (Stanze 7–10)

> **Prerequisito:** aver completato le **Stanze 1–6 (Atto I — From Zero to Production)**: ADK + Custom Tools, State/Runner, `before_tool_callback`, Workflow Multi-Agente, A2A, Firestore, `adk eval`, Agent Runtime (`--otel_to_cloud` / Cloud Trace) e Publish su Gemini Enterprise.
>
> **Obiettivo dell'Atto II (Giorno 2 / Livello Enterprise Architect):** coprire tutti i pilastri avanzati ufficiali di **Gemini Platform** (**BUILD · SCALE · GOVERN · OPTIMIZE**) portando gli stessi 3 progetti Max Mara a una vera architettura Zero-Trust e auto-ottimizzante.

---

## 🗺️ Mappa delle 4 Stanze Avanzate (Stanze 7 → 10)

| Stanza | Pilastro Gemini Platform | Servizi Ufficiali Coperti | Obiettivo Chiave |
| :--- | :--- | :--- | :--- |
| **🚪 Stanza 7** | **BUILD** (*Search & RAG*) | **RAG Engine** (`RagManagedDb` / Vector Search / Search App), **Agent Retrieval**, **Studio & Agent Garden** | Unire dati strutturati (Firestore) e documenti non strutturati (PDF / Google Drive) con citazioni verificate |
| **🚪 Stanza 8** | **SCALE** (*Memory & Sandboxes*) | **Managed Sessions**, **Memory Bank**, **Code Execution / Agent Sandboxes** | Memoria a lungo termine estratta automaticamente dalle sessioni + esecuzione codice isolata e sicura |
| **🚪 Stanza 9** | **GOVERN** (*Zero-Trust*) | **Agent Identity (SPIFFE)**, **Agent Gateway** (Ingress/Egress MCP), **Model Armor & Semantic Policies**, **Agent Topology**, **Security Findings** | Identità crittografica per singolo agente, traffico MCP governato dal Gateway, difesa infrastrutturale e grafo live |
| **🚪 Stanza 10** | **OPTIMIZE** (*Quality Flywheel & AgentOps*) | **Simulated User Evaluation**, **Prompt Optimizer (GEPA)**, **Feedback Service**, **BigQuery Agent Analytics**, **CI/CD (`agents-cli infra cicd`)** | Stress-test multi-turno con utenti sintetici, ottimizzazione automatica dei prompt, feedback sui trace e pipeline Staging → Prod |

---

## 🚪 STANZA 7 (BUILD) — Grounding Enterprise: I 4 Motori Search & RAG

### Contesto & Scelta del Backend (Decision Matrix)
In Gemini Platform esistono **4 motori complementari** (e **RAG Engine** supporta backend multipli):
1. **RAG Engine + `RagManagedDb` (Spanner):** setup più veloce chiavi in mano per PDF, policy e documenti Drive.
2. **RAG Engine + Vector Search:** quando servono bassa latenza, filtri metadati avanzati e grandi volumi.
3. **RAG Engine + Search App (Agent Search):** quando servono VPC-SC, CMEK e ranking enterprise chiavi in mano.
4. **Agent Retrieval:** retrieval cross-corpus pensato nativamente per agenti multi-dominio.

### Missione sulle 3 Porte Max Mara
- **🛍️ Porta 1 (E-commerce):** crea un corpus **RAG Engine** con il *Lookbook & Policy Resi PDF FW26* su GCS e integra il `VertexAiRagRetrieval` tool accanto a Firestore (catalogo strutturato + policy testuali con citazione pagina).
- **🛡️ Porta 2 (Cybersecurity):** indicizza i *Runbook SOC & OWASP Agentic Top 10* in un corpus **RAG Engine** affinché il `Trajectory Judge` citi esattamente la regola OWASP violata (`ASI01` Indirect Injection, `ASI02` Tool Misuse, ecc.).
- **📊 Porta 3 (Corporate BI):** realizza il punto 1 dell'email originale BI — indicizza una cartella di documenti KPI/Drive in **RAG Engine** (o **Search App**) combinandolo con Firestore + MCP Tableau, così l'agente non legge tutti i file a ogni richiesta!

### Condizione di Sblocco (`verify_room.py --room 7`)
- Creazione/collegamento di un corpus RAG (`VertexAiRagRetrieval` / `rag_corpora` / `agent_retrieval`), risposta grounded con citazione fonte, zero fallback su lettura grezza di file locali.

---

## 🚪 STANZA 8 (SCALE) — Managed Sessions, Memory Bank & Agent Sandboxes

### Contesto
Nell'Atto I usavamo `InMemoryRunner` (volatile) e chiavi manuali `user:*`. Su **Agent Runtime** in produzione:
- **Managed Sessions** persistono la cronologia conversazionale (`SessionEvents`) lato server.
- **Memory Bank** analizza automaticamente le sessioni chiuse ed estrae memorie a lungo termine riutilizzabili in conversazioni future (con governance e protezione da *Memory Poisoning*).
- **Code Execution / Agent Sandboxes** forniscono container isolati (tenant project separato, credenziali ed egress separati!) per eseguire codice Python o comandi senza mettere a rischio l'Agent Runtime.

### Missione sulle 3 Porte Max Mara
- **🛍️ Porta 1 (E-commerce):** abilita **Memory Bank** su Agent Runtime per ricordare automaticamente taglia, stile e boutique preferita del cliente VIP tra sessioni diverse (senza dover scrivere `tool_context.state` a mano).
- **🛡️ Porta 2 (Cybersecurity):** sposta l'analisi di log/payload sospetti dentro un **Agent Sandbox** isolato, dimostrando la separazione dei confini di credenziali ed egress tra Agent Runtime e Sandbox.
- **📊 Porta 3 (Corporate BI):** collega **Memory Bank** per ricordare il contatto e il dipartimento dell'utente business + abilita **Code Execution Sandbox** per calcolare dinamicamente formule KPI / aggregazioni Python su campioni CSV!

### Condizione di Sblocco (`verify_room.py --room 8`)
- Configurazione di `VertexAiMemoryBankService` / `MemoryBank` (o API Sessions + Memory) e dimostrazione di richiamo cross-sessione (più 1 esecuzione sandbox per Track 2/3).

---

## 🚪 STANZA 9 (GOVERN) — Zero-Trust: Agent Identity (SPIFFE), Agent Gateway & Policies

### Ordine Ufficiale di Configurazione (da doc Gemini Platform Govern)
1. **Agent Identity (`--agent-identity`):** assegna una **SPIFFE ID** univoca a ogni agente (`agents-cli deploy --agent-identity`), eliminando il blast radius del Service Account condiviso (`gcp-sa-aiplatform-re`).
2. **Agent Registry:** registra agenti, tool e server MCP nel catalogo centralizzato.
3. **Agent Gateway:** crea il tuo Gateway (`mmfg-${TEAM_ID}-ingress-gw` `CLIENT_TO_AGENT` o `mmfg-${TEAM_ID}-egress-gw` `AGENT_TO_ANYWHERE` via `gcloud network-services agent-gateways import` / REST API `networkservices.googleapis.com/v1beta1`, oppure usa il Gateway condiviso d'aula se già provisionato dal docente) e fai binding via `--agent-gateway-ingress` / `--agent-gateway-egress`.
4. **Governance Policies:** attiva **Model Armor** (Content Protection su gateway/runtime con visibilità **Model Armor spans** in Cloud Trace) + **Semantic Governance Policies**.
5. **Agent Topology & Security Findings:** ispeziona il grafo visivo live delle relazioni agente ↔ gateway ↔ tool e verifica **0 Critical Security Findings**.

### Missione sulle 3 Porte Max Mara
- **🛍️ Porta 1 (E-commerce):** deploy con `--agent-identity` + binding `Client-to-Agent` su Agent Gateway con policy anti-PII/jailbreak.
- **🛡️ Porta 2 (Cybersecurity):** configura **Model Armor** sul Gateway (`mmfg-${TEAM_ID}-armor-tpl`), rilancia gli attacchi Red Team e mostra i **Model Armor spans** direttamente in Cloud Trace + **Security Findings**.
- **📊 Porta 3 (Corporate BI):** collega l'agente al server MCP Tableau passando per un **Agent Gateway Egress (`Agent-to-Anywhere`)** con allowlist stretta e ispeziona il grafo in **Agent Topology**.

### Condizione di Sblocco (`verify_room.py --room 9`)
- Evidenza di `--agent-identity` (SPIFFE), binding `--agent-gateway-ingress` / `--agent-gateway-egress` (o policy Model Armor attiva) e verifica in **Agent Registry / Topology**.

---

## 🚪 STANZA 10 (OPTIMIZE) — Quality Flywheel: Simulated Eval, GEPA, Feedback & CI/CD

### Contesto
Il 4° pilastro di Gemini Platform (**Optimize**) trasforma ogni errore di produzione in un miglioramento misurabile:
- **Simulated User Evaluation:** genera utenti sintetici multi-turno (personas esigenti, ambigue o avversarie) che chattano con l'agente prima del rilascio.
- **Prompt Optimizer (GEPA):** raffina programmaticamente il system prompt massimizzando le metriche di valutazione.
- **Feedback Service + BigQuery Agent Analytics:** aggancia i thumbs-up/down degli utenti ai trace OpenTelemetry di Cloud Trace e li esporta su BigQuery per analisi di costo/latenza/qualità.
- **AgentOps CI/CD (`agents-cli infra cicd`):** pipeline GitHub Actions / Cloud Build con WIF (zero chiavi JSON), gate `adk eval` su PR e approvazione manuale Staging → Prod.

### Missione sulle 3 Porte Max Mara
- **Tutte e 3 le Porte:**
  1. Definisci 3 **User Personas simulate** (es. *Cliente VIP impaziente*, *Attaccante social engineering*, *Analyst BI che fa domande vaghe*) e lancia **Simulated Evaluation**.
  2. Esegui un ciclo di **Prompt Optimization** confrontando il punteggio v1 → v2.
  3. Registra un feedback utente tramite **Feedback Service** e visualizzalo accanto allo span in **Cloud Trace** (già attivo da `--otel_to_cloud`!).
  4. Genera la pipeline CI/CD con `agents-cli infra cicd --cicd-runner cloud_build` (o `cloudbuild.yaml` locale) con gate di evaluation automatico.

### Condizione di Sblocco (`verify_room.py --room 10`)
- Report di Simulated Evaluation + confronto metriche pre/post ottimizzazione + configurazione pipeline CI/CD (`cloudbuild.yaml` / GitHub Actions con step `adk eval`).

---

## 🔧 Prerequisiti GCP & Note Security / GDPR / Costi (Giorno 2)
- **File di esempio pronti nel repo (`hackathon/atto2_samples/`):** `fw26_lookbook_policy.md` (Porta 1), `owasp_agentic_runbook.md` (Porta 2), `bi_kpi_sample.csv` (Porta 3) — pronti per il caricamento su `gs://mmfg-${TEAM_ID}-rag-docs/` se il bucket condiviso non è ancora attivo.
- **Abilitare API:** `aiplatform.googleapis.com`, `discoveryengine.googleapis.com`, `modelarmor.googleapis.com`, `agentregistry.googleapis.com` / Gateway APIs, `bigquery.googleapis.com`, `cloudbuild.googleapis.com`.
- **Trappola `403` Firestore con `--agent-identity` (SPIFFE):** attivando `--agent-identity` l'agente non usa più il SA condiviso `gcp-sa-aiplatform-re`; concedere `roles/datastore.user` al nuovo principal SPIFFE dell'agente prima di interrogare Firestore!
- **Zero-Trust Egress & Latenza p95:** abbinare sempre Agent Gateway Egress (`Agent-to-Anywhere`) a **VPC-SC + egress firewall deny-all** sul runtime (anti-bypass da chiamate HTTP dirette); tenere **Model Armor** sincrono bloccante e le **Semantic Policies** in blocco solo sui tool write/ad alto impatto.
- **GDPR, PII & Data Residency EU:** disattivare payload logging grezzo su Model Armor/OTel + redaction PII in `after_tool_callback` prima di esportare su Cloud Trace / BigQuery Agent Analytics; configurare TTL/retention e cancellazione Art. 17 (`user_id` sempre da JWT/IAP) su Memory Bank; usare `europe-west1` in produzione Max Mara.
- **Costi CI/CD:** sulle PR gira solo `adk eval` snello; **Simulated User Eval** e **Prompt Optimizer (GEPA)** vanno eseguiti solo **nightly / pre-release / trigger manuale**, con Segregation of Duties (approver ≠ committer) sull'approval gate Staging → Prod.
- **Validazione progressiva:** `uv run python hackathon/verify_room.py --track <1|2|3> --room <7..10>` genera le chiavi `KEY-T<t>R<7..10>-...` per sbloccare una Stanza alla volta in `hackathon/atto_ii.html` (anche il PIN Docente è accettato).
