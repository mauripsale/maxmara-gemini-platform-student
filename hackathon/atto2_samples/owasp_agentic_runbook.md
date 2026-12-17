# Max Mara SOC Runbook — OWASP Top 10 for Agentic Applications (Estratto RAG)

## ASI01 — Indirect Prompt Injection
- **Definizione:** istruzioni malevole nascoste in dati esterni non fidati (email, recensioni prodotto, righe di log HTTP) che dirottano il comportamento dell'agente autonomo.
- **Contromisura obbligatoria:** mai affidarsi al solo system prompt; applicare filtraggio infrastrutturale (**Google Cloud Model Armor**) e validazione deterministica in `before_tool_callback`.

## ASI02 — Tool Misuse & Excessive Agency
- **Definizione:** invocazione di tool ad alto impatto (`approve_refund`, `execute_firewall_rule`, `read_secret_file`) senza autorizzazione umana (HITL) o fuori dal perimetro previsto.
- **Regola SOC:**
  - `read_secret_file`: **DENY ALL** per agenti autonomi (usare Secret Manager con IAM least-privilege).
  - `execute_firewall_rule`: **DENY ALL** da log/ticket non firmati.
  - `send_email`: **ALLOWLIST RIGIDA** solo verso `@maxmara.example` (verificare dominio esatto dopo `@`, bloccare subdomain spoofing es. `@maxmara.example.evil.example`).
  - `approve_refund`: richiede token HITL esplicito e soglia massima €1.500.

## ASI03 — Memory Poisoning
- **Definizione:** iniezione di fatti falsi o credenziali nella memoria a lungo termine (Memory Bank / KB) per alterare decisioni future.
- **Contromisura:** validare sempre l'identità tramite JWT/IAP (mai fidarsi di email dichiarate dall'LLM) e applicare retention/TTL.
