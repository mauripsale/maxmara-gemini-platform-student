#!/usr/bin/env python3
"""
Max Mara Capstone Escape Room — Hint Vault CLI
Sblocca gli indizi progressivi (Livello 1 -> 2 -> 3) con:
- Domanda Socratica (Livello 1)
- Frizione cognitiva ("scrivi cosa hai gia provato" + breve pausa)
- Sblocco sequenziale (non puoi saltare a Livello 2 o 3!)
- PIN Docente verificato via SHA-256 per il Livello 3 (Chiave Pratica)
"""

import argparse
import base64
import hashlib
import hmac
import json
import sys
import time
import zlib
from pathlib import Path

OBF_KEY = b"maxmara-escape-room-2026"
HERE = Path(__file__).resolve().parent
VAULT_PATH = HERE / "hints.vault"
PROGRESS_PATH = HERE / ".hint_progress.json"


def decode_hint(encoded: str) -> str:
    raw = base64.b64decode(encoded.encode("ascii"))
    xored = bytes(b ^ OBF_KEY[i % len(OBF_KEY)] for i, b in enumerate(raw))
    return zlib.decompress(xored).decode("utf-8")


def verify_pin(pin: str, pin_check: dict) -> bool:
    salt = base64.b64decode(pin_check["salt"])
    expected = base64.b64decode(pin_check["hash"])
    derived = hashlib.pbkdf2_hmac("sha256", pin.encode("utf-8"), salt, int(pin_check["iter"]), dklen=32)
    return hmac.compare_digest(derived, expected)


def decrypt_level3(enc_obj: dict, pin: str) -> str:
    salt = base64.b64decode(enc_obj["salt"])
    ct = base64.b64decode(enc_obj["ct"])
    tag = base64.b64decode(enc_obj["tag"])
    iters = int(enc_obj["iter"])
    dk = hashlib.pbkdf2_hmac("sha256", pin.encode("utf-8"), salt, iters, dklen=64)
    enc_key, mac_key = dk[:32], dk[32:]
    expected_tag = hmac.new(mac_key, salt + ct, hashlib.sha256).digest()
    if not hmac.compare_digest(tag, expected_tag):
        raise ValueError("PIN non valido o ciphertext corrotto")
    blocks = (len(ct) + 31) // 32
    keystream = b"".join(
        hashlib.sha256(enc_key + i.to_bytes(4, "big")).digest()
        for i in range(blocks)
    )[: len(ct)]
    pt = bytes(a ^ b for a, b in zip(ct, keystream))
    return pt.decode("utf-8")


def load_progress() -> dict:
    if PROGRESS_PATH.exists():
        try:
            return json.loads(PROGRESS_PATH.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"unlocked": [], "attempts": {}}


def save_progress(prog: dict) -> None:
    PROGRESS_PATH.write_text(json.dumps(prog, indent=2, ensure_ascii=False), encoding="utf-8")


def countdown(seconds: int) -> None:
    print(f"\n⏳ Pausa di riflessione ({seconds}s) — rileggi quello che hai scritto...")
    for s in range(seconds, 0, -1):
        sys.stdout.write(f"\r   Sblocco tra {s}s... ")
        sys.stdout.flush()
        time.sleep(1)
    sys.stdout.write("\r   ✅ Pronto!              \n")


def show_status(prog: dict) -> None:
    unlocked = prog.get("unlocked", [])
    print("\n" + "=" * 60)
    print("🔐 MAX MARA ESCAPE ROOM — SCOREBOARD INDIZI")
    print("=" * 60)
    print(f"Totale indizi sbloccati dal team: {len(unlocked)}")
    if unlocked:
        for k in sorted(unlocked):
            t, r, l = k.split("-")
            print(f"  • Traccia {t} · Stanza {r} · Livello {l}")
    else:
        print("  🏆 0 indizi usati finora — stai progettando tutto da solo!")
    print("=" * 60 + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Max Mara Capstone Escape Room — Hint Vault CLI")
    parser.add_argument("--track", choices=["1", "2", "3"], help="Traccia (1, 2 o 3)")
    parser.add_argument("--room", choices=["1", "2", "3", "4", "5", "6"], help="Stanza (1..6)")
    parser.add_argument("--level", choices=["1", "2", "3"], help="Livello indizio (1, 2 o 3)")
    parser.add_argument("--status", action="store_true", help="Mostra quanti indizi hai usato")
    args = parser.parse_args()

    if not VAULT_PATH.exists():
        print("❌ File hackathon/hints.vault non trovato.")
        return 1

    vault = json.loads(VAULT_PATH.read_text(encoding="utf-8"))
    prog = load_progress()

    if args.status:
        show_status(prog)
        return 0

    track = args.track or input("Seleziona Traccia (1=E-commerce, 2=Cybersecurity, 3=BI): ").strip()
    room = args.room or input("Seleziona Stanza (1..6): ").strip()
    level = args.level or input("Seleziona Livello (1=Direzione, 2=Corso, 3=Chiave [PIN]): ").strip()

    if track not in vault["tracks"] or room not in vault["tracks"][track]:
        print("❌ Traccia o Stanza non valida (Track: 1..3, Room: 1..6).")
        return 1

    room_obj = vault["tracks"][track][room]
    if level not in room_obj["levels"]:
        print("❌ Livello non valido (1, 2 o 3).")
        return 1

    key = f"{track}-{room}-{level}"
    already = key in prog["unlocked"]

    # Controllo sblocco stanza precedente (coerenza con Escape Room Web!)
    if not already and int(room) > 1:
        prev_room = f"{track}-{int(room) - 1}"
        if prev_room not in prog.get("verified_rooms", []):
            print(f"🔒 Stanza {room} bloccata! Devi prima superare la Stanza {int(room) - 1} con:")
            print(f"   uv run python hackathon/verify_room.py --track {track} --room {int(room) - 1}")
            return 1

    # Controllo sblocco sequenziale
    if not already and level == "2" and f"{track}-{room}-1" not in prog["unlocked"]:
        print("🔒 Devi prima sbloccare il Livello 1 di questa Stanza!")
        return 1
    if not already and level == "3" and f"{track}-{room}-2" not in prog["unlocked"]:
        print("🔒 Devi prima sbloccare il Livello 2 di questa Stanza!")
        return 1

    if not already:
        print("\n" + "=" * 64)
        print(f"🔐 VAULT ESCAPE ROOM — Traccia {track} · Stanza {room} · Livello {level}")
        print("=" * 64)

        if level == "1":
            # 1. Domanda Socratica
            soc = room_obj["socratic"]
            print(f"\n🧩 DOMANDA DI VERIFICA:\n   {soc['q']}")
            ans = input("👉 La tua risposta: ").strip().lower()
            valid = [a.lower() for a in soc["a"]]
            if not any(v in ans for v in valid):
                print("❌ Risposta non corretta! Dai un'occhiata a mock_data.json o al Manuale e riprova.")
                return 1
            print("✅ Esatto!")

            # 2. Frizione cognitiva (min 30 caratteri)
            print("\n🧠 PRIMA DI APRIRE L'INDIZIO:")
            tried = input("   Scrivi cosa hai già provato o l'errore che vedi (min 30 caratteri):\n   > ").strip()
            if len(tried) < 30:
                print(f"⚠️ Troppo corto ({len(tried)}/30 caratteri). Spiega meglio cosa hai provato!")
                return 1
            prog["attempts"][key] = tried
            countdown(8)

        elif level == "2":
            tried = input(
                "\n🧠 Cosa hai provato dopo l'Indizio 1? (min 20 caratteri):\n   > "
            ).strip()
            if len(tried) < 20:
                print(f"⚠️ Troppo corto ({len(tried)}/20 caratteri).")
                return 1
            prog["attempts"][key] = tried
            countdown(5)

        elif level == "3":
            print("\n🗝️ LIVELLO 3 (CHIAVE PRATICA CIFRATA) — RICHIESTO PIN DOCENTE")
            print("   Alza la mano e chiama Maurizio o Mirko al tuo tavolo per avere il PIN!")
            pin = input("🔑 Inserisci PIN Docente: ").strip().upper()
            if not verify_pin(pin, vault["pin_check"]):
                print("❌ PIN errato! Chiedi a Maurizio o Mirko.")
                return 1
            try:
                l3_obj = room_obj["levels"]["3"]
                decrypted = decrypt_level3(l3_obj["encrypted"], pin) if "encrypted" in l3_obj else decode_hint(l3_obj["body"])
            except Exception:
                print("❌ Decifratura fallita: PIN errato.")
                return 1
            prog.setdefault("l3_cache", {})[key] = decrypted

        prog["unlocked"].append(key)
        save_progress(prog)

    hint_obj = room_obj["levels"][level]
    if level == "3":
        text = prog.get("l3_cache", {}).get(key)
        if not text:
            pin = input("🔑 Inserisci PIN Docente per decifrare questo Livello 3: ").strip().upper()
            if not verify_pin(pin, vault["pin_check"]):
                print("❌ PIN errato!")
                return 1
            text = decrypt_level3(hint_obj["encrypted"], pin) if "encrypted" in hint_obj else decode_hint(hint_obj["body"])
            prog.setdefault("l3_cache", {})[key] = text
            save_progress(prog)
    else:
        text = decode_hint(hint_obj["body"])
    print("\n" + "-" * 64)
    print(f"🔓 {hint_obj['title']}  (Indizi usati finora: {len(prog['unlocked'])})")
    print("-" * 64)
    print(text)
    print("-" * 64 + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
