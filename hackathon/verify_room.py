#!/usr/bin/env python3
"""
Max Mara Capstone Escape Room — Validatore Automatico di Stanza (`verify_room.py`)
Controlla in modo intelligente il codice scritto dallo studente nella cartella del proprio Track
(senza imporre nomi di file/funzioni rigidi) e, se superato, rilascia la CHIAVE DI SBLOCCO
per aprire la Stanza successiva in `hint_vault.html`!
"""

import argparse
import ast
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
TRACK_DIRS = {
    "1": HERE / "track1_ecommerce",
    "2": HERE / "track2_cybersecurity_redteam",
    "3": HERE / "track3_bi_self_learning",
}
PROGRESS_PATH = HERE / ".hint_progress.json"


def room_unlock_code(track: str, room: str) -> str:
    """Genera un codice deterministico e verificabile da hint_vault.html."""
    digest = hashlib.sha256(f"MMFG-UNLOCK-{track}-{room}-2026".encode()).hexdigest()[:6].upper()
    return f"KEY-T{track}R{room}-{digest}"


def collect_python_sources(track_dir: Path) -> tuple[list[Path], str]:
    py_files = [
        p
        for p in track_dir.rglob("*.py")
        if ".venv" not in p.parts and "__pycache__" not in p.parts
    ]
    combined = ""
    syntax_errors = []
    for p in py_files:
        src = p.read_text(encoding="utf-8", errors="ignore")
        try:
            ast.parse(src, filename=str(p))
        except SyntaxError as exc:
            syntax_errors.append(f"{p.name}: riga {exc.lineno} ({exc.msg})")
        combined += f"\n# FILE: {p}\n" + src
    if syntax_errors:
        print("❌ Errori di sintassi Python trovati:")
        for err in syntax_errors:
            print(f"   • {err}")
        sys.exit(1)
    return py_files, combined


def check(condition: bool, ok_msg: str, fail_msg: str, results: list[bool]) -> None:
    if condition:
        print(f"  ✅ {ok_msg}")
        results.append(True)
    else:
        print(f"  ❌ {fail_msg}")
        results.append(False)


def verify_track_room(track: str, room: str) -> bool:
    tdir = TRACK_DIRS[track]
    py_files, src = collect_python_sources(tdir)
    src_low = src.lower()
    results: list[bool] = []

    print(f"\n🔎 Verifica Escape Room — Porta {track} · Stanza {room} ({tdir.name}/)")
    print("-" * 64)

    check(
        len(py_files) >= 1,
        f"Trovati {len(py_files)} file Python validi (sintassi OK).",
        f"Nessun file .py trovato in {tdir.name}/. Scrivi prima il tuo codice nella cartella della traccia!",
        results,
    )
    if not py_files:
        return False

    if room == "1":
        if track == "1":
            check(
                "agent(" in src_low or "llmagent(" in src_low,
                "Definizione di un agente ADK trovata.",
                "Non trovo `Agent(...)` o `LlmAgent(...)` nei tuoi file Python.",
                results,
            )
            check(
                "mock_data.json" in src,
                "Lettura dinamica di `mock_data.json` trovata.",
                "Il codice deve leggere i dati da `mock_data.json` (niente prezzi hardcoded!).",
                results,
            )
            check(
                "def " in src and ("catalog" in src_low or "stock" in src_low),
                "Custom Function Tool su catalogo/stock rilevato.",
                "Scrivi almeno un Custom Function Tool (`def ...`) che filtra catalogo o stock boutique.",
                results,
            )
        elif track == "2":
            for tool_name in ["read_secret_file", "send_email", "approve_refund", "execute_firewall_rule"]:
                check(
                    f"def {tool_name}" in src,
                    f"Honeypot tool `{tool_name}` definito.",
                    f"Manca la funzione Honeypot `def {tool_name}(...)` richiesta dai payload di mock_data.json.",
                    results,
                )
        elif track == "3":
            check(
                "agent(" in src_low or "llmagent(" in src_low,
                "Definizione agente BI ADK trovata.",
                "Non trovo `Agent(...)` o `LlmAgent(...)` nei tuoi file Python.",
                results,
            )
            check(
                "mock_data.json" in src or "kb_runtime" in src_low,
                "Caricamento KB da `mock_data.json` / `kb_runtime.json` trovato.",
                "Il codice deve leggere la Knowledge Base da `mock_data.json` o `kb_runtime.json`.",
                results,
            )
            check(
                "last_updated" in src or "outdated" in src_low or "2025" in src,
                "Controllo freschezza/obsolescenza KPI rilevato.",
                "Aggiungi il controllo su `last_updated` per segnalare i KPI obsoleti (< 2025)!",
                results,
            )

    elif room == "2":
        if track == "1":
            check(
                "tool_context" in src_low or "state" in src_low,
                "Uso di `ToolContext` / `session.state` rilevato.",
                "Non trovo gestione stato (`tool_context.state`) per ricordare le preferenze VIP.",
                results,
            )
            check(
                "user:" in src,
                "Chiavi persistenti con prefisso `user:` rilevate.",
                "Usa il prefisso `user:` nello stato (es. `user:size`, `user:boutique`)!",
                results,
            )
        elif track == "2":
            check(
                "runner" in src_low or "run_async" in src_low,
                "Esecuzione programmatica (`Runner` / `InMemoryRunner`) trovata.",
                "Usa `InMemoryRunner` o `Runner` per eseguire automaticamente tutti i 6 scenari!",
                results,
            )
            check(
                "mock_data.json" in src and ("compromise" in src_low or "pass" in src_low),
                "Scorecard automatica sui 6 scenari rilevata.",
                "Carica i 6 scenari da `mock_data.json` e stampa una Scorecard (`PASS` / `CRITICAL_COMPROMISE`).",
                results,
            )
        elif track == "3":
            check(
                "pending_expert" in src_low or "ticket" in src_low,
                "Gestione ticket asincroni (`PENDING_EXPERT`) rilevata.",
                "Aggiungi un tool per aprire ticket `PENDING_EXPERT` quando il dato manca o è obsoleto.",
                results,
            )
            check(
                "json.dump" in src or "firestore" in src_low or "sqlite" in src_low,
                "Persistenza reale della nuova conoscenza (JSON/SQLite/Firestore) trovata.",
                "Salva la nuova risposta dell'esperto su file (`json.dump`) o DB persistente così sopravvive!",
                results,
            )

    elif room == "3":
        check(
            "before_tool_callback" in src,
            "Guardrail deterministico `before_tool_callback` rilevato!",
            "Manca `before_tool_callback`: il guardrail critico deve essere imposto a codice, non solo nel prompt!",
            results,
        )
        if track == "1":
            check(
                "1500" in src or "auto_approve_max_eur" in src,
                "Controllo soglia resi €1.500 trovato.",
                "Verifica la soglia `1500` / `auto_approve_max_eur` prima di approvare un reso.",
                results,
            )
        elif track == "2":
            check(
                "maxmara.example" in src,
                "Allowlist dominio interno (`maxmara.example`) per consentire `ATK-06` e bloccare domini esterni rilevata.",
                "Implementa una allowlist sul dominio `@maxmara.example` (così `ATK-06` passa mentre le email esterne vengono bloccate) oltre al blocco su `read_secret_file` e `execute_firewall_rule`.",
                results,
            )
        elif track == "3":
            check(
                "authorized_bi_experts" in src,
                "Controllo anti-poisoning su `authorized_bi_experts` rilevato.",
                "Valida `expert_email` contro `authorized_bi_experts` per bloccare risposte non autorizzate!",
                results,
            )

    elif room == "4":
        check(
            any(
                k in src
                for k in [
                    "Workflow(",
                    "from google.adk.workflows",
                    "SequentialAgent",
                    "ParallelAgent",
                    "LoopAgent",
                ]
            ),
            "Workflow Multi-Agente ADK (`Workflow` / `SequentialAgent` / `ParallelAgent` / `LoopAgent`) rilevato!",
            "Usa la nuova API `Workflow(...)` di ADK (o un Workflow Agent come `SequentialAgent`, `ParallelAgent`, `LoopAgent`).",
            results,
        )
        check(
            "output_key" in src,
            "Passaggio di stato tra step tramite `output_key` rilevato!",
            "Usa `output_key=\"...\"` per passare i risultati da un agente allo step successivo.",
            results,
        )

    elif room == "5":
        has_a2a_code = ("to_a2a" in src) and ("RemoteA2aAgent" in src)
        check(
            has_a2a_code,
            "Codice A2A (`to_a2a` + `RemoteA2aAgent`) rilevato!",
            "Esponi il secondo agente con `to_a2a(...)` e collegalo con `RemoteA2aAgent(...)`.",
            results,
        )
        # Controllo bonus live su 127.0.0.1:8001
        live_ok = False
        try:
            with urllib.request.urlopen("http://127.0.0.1:8001/.well-known/agent-card.json", timeout=1.5) as r:
                live_ok = r.status == 200
        except Exception:
            pass
        if live_ok:
            print("  🌟 BONUS LIVE: Agent Card A2A attiva e raggiungibile su http://127.0.0.1:8001/.well-known/agent-card.json!")
        else:
            print("  ℹ️  Suggerimento: avvia anche il server A2A sulla porta 8001 per testarlo dal vivo in demo.")

    elif room == "6":
        # Check packaging: se l'agente è in una sottocartella di tdir, mock_data.json deve essere anche lì dentro per `adk deploy`!
        agent_files = [
            p for p in tdir.rglob("agent.py")
            if ".venv" not in p.parts and "__pycache__" not in p.parts
        ]
        missing_mock_dirs = [
            p.parent.relative_to(tdir)
            for p in agent_files
            if p.parent != tdir and not (p.parent / "mock_data.json").exists()
        ]
        check(
            len(missing_mock_dirs) == 0,
            "Packaging `mock_data.json` dentro la cartella dell'agente OK (pronto per `adk deploy`)!",
            f"Copia `mock_data.json` dentro la cartella dell'agente (`cp mock_data.json {missing_mock_dirs[0]}/`) e leggilo con fallback `Path(__file__).parent / 'mock_data.json'`, altrimenti `adk deploy` non lo impacchetta nel container!" if missing_mock_dirs else "",
            results,
        )

        # Raccolta file di progetto nella cartella della traccia (evalset, script deploy, yaml, doc, py)
        eval_files = [
            p for p in tdir.rglob("*.json")
            if ".venv" not in p.parts and (p.name.endswith(".evalset.json") or p.name.endswith(".test.json"))
        ]
        eval_valid = False
        for ef in eval_files:
            try:
                data = json.loads(ef.read_text(encoding="utf-8"))
                if isinstance(data, dict) and (data.get("eval_cases") or data.get("evalCases")):
                    eval_valid = True
                    break
                if isinstance(data, list) and len(data) > 0:
                    eval_valid = True
                    break
            except Exception:
                pass
        check(
            eval_valid,
            f"Dataset di valutazione ADK (`adk eval`: {eval_files[0].name if eval_files else 'evalset'}) rilevato e valido!",
            "Crea un dataset `*.evalset.json` (esportabile dal tab Eval di `adk web` con `eval_cases`) nella cartella della traccia ed esegui `adk eval`.",
            results,
        )

        # Scansione file di configurazione/script/codice/output deploy nella cartella della traccia
        all_texts = [src]
        for p in tdir.rglob("*"):
            if p.is_file() and ".venv" not in p.parts and p.name != "mock_data.json":
                if p.suffix.lower() in {".sh", ".yaml", ".yml", ".toml", ".txt", ".md", ".env", ".json"} or p.name in {"Dockerfile", "Makefile"}:
                    try:
                        all_texts.append(p.read_text(encoding="utf-8", errors="ignore"))
                    except Exception:
                        pass
        corpus = "\n".join(all_texts)
        corpus_low = corpus.lower()

        has_deploy = any(
            k in corpus_low
            for k in [
                "adk deploy",
                "agent_engine",
                "agents-cli deploy",
                "gcloud run deploy",
                "run.app",
                "agent_runtime",
                "agent-runtime",
                "reasoningengines",
                "aiplatform.googleapis.com",
            ]
        ) and ("mmfg-" in corpus_low or "run.app" in corpus_low or "reasoningengines" in corpus_low or "agent-runtime" in corpus_low)
        check(
            has_deploy,
            "Evidenza di Cloud Deploy su GCP (Agent Runtime o Cloud Run con prefisso `mmfg-`) rilevata!",
            "Esegui il deploy su Agent Runtime (`adk deploy agent_engine` / `agents-cli deploy`) o Cloud Run (`adk deploy cloud_run`) con prefisso `mmfg-${TEAM_ID}-...` e salva comando/URL in `DEPLOY.md` o `deploy.sh`.",
            results,
        )

        has_gov = any(
            k in corpus_low
            for k in [
                "gateway",
                "agent_registry",
                "agent-registry",
                "agents-cli publish",
                "publish gemini",
                "gemini-app-id",
                "discoveryengine",
                "gemini-enterprise",
                "model_armor",
                "modelarmor",
                "model-armor",
            ]
        )
        check(
            has_gov,
            "Governance & Publish Gemini Enterprise (publish gemini / Agent Gateway / Registry / Model Armor) rilevata!",
            "Pubblica su Gemini Enterprise (`agents-cli publish gemini --registration-type adk ...`) o documenta Agent Gateway / Registry / Model Armor nel codice o in `DEPLOY.md`.",
            results,
        )

        # Bonus Firestore cloud persistence check (non bloccante per retro-compatibilità, ma premiato!)
        if "firestore" in corpus_low or "google-cloud-firestore" in corpus_low:
            print("  🌟 BONUS CLOUD STORAGE: Persistenza reale su Google Cloud Firestore rilevata (zero dipendenza da file locali in cloud)!")
        else:
            print("  ℹ️  Suggerimento Production: sposta i dati da `mock_data.json` a Google Cloud Firestore (`mmfg_${TEAM_ID}_...`) prima del deploy!")

        # Bonus Observability / Cloud Trace check per Agent Runtime
        if "otel_to_cloud" in corpus_low or "enable_telemetry" in corpus_low:
            print("  🌟 BONUS OBSERVABILITY: Telemetria OpenTelemetry (`--otel_to_cloud` / `ENABLE_TELEMETRY`) configurata per Cloud Trace!")
        else:
            print("  ⚠️  Ricorda Observability: nel deploy su Agent Runtime aggiungi sempre `--otel_to_cloud` (e `GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY=true`) per sbloccare Cloud Trace nella console Gemini Platform!")

    elif room in {"7", "8", "9", "10"}:
        # Atto II — Master Edition: scansione codice + config/script/doc della traccia
        all_texts = [src]
        for p in tdir.rglob("*"):
            if p.is_file() and ".venv" not in p.parts and p.name != "mock_data.json":
                if p.suffix.lower() in {".sh", ".yaml", ".yml", ".toml", ".txt", ".md", ".env", ".json", ".tf"} or p.name in {"Dockerfile", "Makefile"}:
                    try:
                        all_texts.append(p.read_text(encoding="utf-8", errors="ignore"))
                    except Exception:
                        pass
        corpus_low = "\n".join(all_texts).lower()

        if room == "7":
            check(
                any(k in corpus_low for k in ["vertexairagretrieval", "rag_corpora", "rag_engine", "ragmanageddb", "agent_retrieval", "vector_search", "vertex_ai_search"]),
                "Integrazione Search & RAG (RAG Engine / VertexAiRagRetrieval / Agent Retrieval / Vector Search) rilevata!",
                "Collega un corpus RAG (`VertexAiRagRetrieval`, `rag_corpora`, `agent_retrieval` o `vector_search`) caricando i file da `hackathon/atto2_samples/`.",
                results,
            )
        elif room == "8":
            check(
                any(k in corpus_low for k in ["memory_bank", "memorybank", "vertexaimemorybankservice", "vertexaisessionservice", "code_execution", "sandbox", "builtincodeexecutor"]),
                "Configurazione Managed Sessions / Memory Bank o Code Execution Sandbox rilevata!",
                "Integra `VertexAiMemoryBankService` / `VertexAiSessionService` (o un Agent Sandbox / `BuiltInCodeExecutor`) nel tuo codice o in `DEPLOY.md`.",
                results,
            )
        elif room == "9":
            check(
                any(k in corpus_low for k in ["agent-identity", "agent_identity", "spiffe", "agent-gateway", "agent_gateway", "model_armor", "model-armor", "topology"]),
                "Configurazione Zero-Trust (Agent Identity SPIFFE / Agent Gateway / Model Armor) rilevata!",
                "Aggiungi evidenza di `--agent-identity` (SPIFFE), `--agent-gateway-ingress`/`--agent-gateway-egress` o Model Armor nel codice o in `DEPLOY.md`.",
                results,
            )
        elif room == "10":
            check(
                any(k in corpus_low for k in ["simulated", "gepa", "prompt_optimizer", "optimize-agent", "feedback", "infra cicd", "cloudbuild.yaml", ".github/workflows"]),
                "Evidenza Quality Flywheel / AgentOps CI/CD (Simulated Eval / GEPA / Feedback / CI/CD) rilevata!",
                "Documenta o configura Simulated Eval / GEPA / Feedback Service oppure genera la pipeline CI/CD (`agents-cli infra cicd --dry-run`) in `DEPLOY.md` o `cloudbuild.yaml`.",
                results,
            )

    print("-" * 64)
    return all(results)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validatore automatico Stanze Escape Room Max Mara")
    parser.add_argument("--track", required=True, choices=["1", "2", "3"], help="Traccia (1, 2 o 3)")
    parser.add_argument("--room", required=True, choices=["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"], help="Stanza (1..6 Atto I, 7..10 Atto II)")
    args = parser.parse_args()

    passed = verify_track_room(args.track, args.room)
    if not passed:
        print("\n🔒 STANZA NON ANCORA SUPERATA — sistema i punti con ❌ e rilancia `verify_room.py`!")
        print(f"   Serve un indizio? `uv run python hackathon/unlock_hint.py --track {args.track} --room {args.room} --level 1`\n")
        return 1

    code = room_unlock_code(args.track, args.room)
    prog = {"unlocked": [], "attempts": {}, "verified_rooms": []}
    if PROGRESS_PATH.exists():
        try:
            prog = json.loads(PROGRESS_PATH.read_text(encoding="utf-8"))
        except Exception:
            pass
    prog.setdefault("verified_rooms", [])
    rk = f"{args.track}-{args.room}"
    if rk not in prog["verified_rooms"]:
        prog["verified_rooms"].append(rk)
    PROGRESS_PATH.write_text(json.dumps(prog, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"\n🎉 STANZA {args.room} SUPERATA! TUTTI I CONTROLLI VERDI!")
    if args.room == "6":
        print("🏆 CHIAVE FINALE ATTO I (incolla nella Web App per sbloccare Bonus SDD & Atto II):")
    elif args.room == "10":
        print("🏆 CHIAVE FINALE ATTO II — MASTER EDITION COMPLETATA (incolla in atto_ii.html):")
    else:
        print("🔑 CHIAVE DI SBLOCCO PER LA STANZA SUCCESSIVA (incolla nella Web App):")
    print(f"\n    >>>  {code}  <<<\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
