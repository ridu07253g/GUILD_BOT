# ═══════════════════════════════════════════════════════════════
# bot_main.py — Nahid H4cks  |  Owner: Nahid H4cks
# Run system same as 1.zip panel
# TG: @NahidH4cks  |  Channel: @nahidh4cks  |  YT: @NahidH4cksIsBack
# ═══════════════════════════════════════════════════════════════

import asyncio
import os
import sys
from pathlib import Path

# Make sure panel can set region / admin via env
REGION_PREF = os.environ.get("NAHID_REGION", os.environ.get("PRN_REGION", "BD"))
ADMIN_FROM_ENV = os.environ.get("NAHID_ADMIN_UID", os.environ.get("PRN_ADMIN_UID", ""))

def load_account():
    """accounts.json (panel থেকে সেভ করা) → না থাকলে env → না থাকলে prnacc"""
    try:
        import json
        d = json.load(open(Path(__file__).resolve().parent / "accounts.json", encoding="utf-8"))
        uid = str(d.get("uid", "")).strip()
        pw = str(d.get("password", "")).strip()
        nick = d.get("nickname", "")
        region = str(d.get("region", REGION_PREF) or REGION_PREF).strip().upper()
        admin = str(d.get("admin_uid", "") or ADMIN_FROM_ENV or "").strip()
        return uid, pw, nick, region, admin
    except Exception:
        return (
            os.environ.get("PRN_BOT_UID") or os.environ.get("NAHID_BOT_UID", ""),
            os.environ.get("PRN_BOT_PASSWORD") or os.environ.get("NAHID_BOT_PASSWORD", ""),
            "",
            REGION_PREF,
            ADMIN_FROM_ENV,
        )

BOT_UID, BOT_PASSWORD, BOT_NICK, REGION, ADMIN_UID = load_account()

# Inject into environment for bot_runner
os.environ["PRN_BOT_UID"] = BOT_UID
os.environ["PRN_BOT_PASSWORD"] = BOT_PASSWORD
os.environ["NAHID_BOT_UID"] = BOT_UID
os.environ["NAHID_BOT_PASSWORD"] = BOT_PASSWORD
os.environ["BOT_UID"] = BOT_UID
os.environ["BOT_PASSWORD"] = BOT_PASSWORD
os.environ["PRN_REGION"] = REGION
os.environ["NAHID_REGION"] = REGION
if ADMIN_UID:
    os.environ["PRN_ADMIN_UID"] = ADMIN_UID
    os.environ["NAHID_ADMIN_UID"] = ADMIN_UID
    os.environ["ADMIN_UID"] = ADMIN_UID

print(f"▶ Nahid H4cks starting | UID={BOT_UID} | Region={REGION} | Admin={ADMIN_UID or 'default'}")

import bot_runner
if hasattr(bot_runner, "StarTinG"):
    try:
        asyncio.run(bot_runner.StarTinG())
    except KeyboardInterrupt:
        print("\n▌ Bot stopped — Nahid H4cks ▌")
else:
    raise SystemExit("bot_runner.StarTinG not found")
