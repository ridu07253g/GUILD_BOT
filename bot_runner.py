
import asyncio
import time
import sys
import os

try:
    from cfonts import render
except Exception:
    def render(text, colors=None, align=None):
        return str(text)

import core
import bot_core

from bot_core import (
    TcPOnLine, TcPChaT,
    build_ob56_online_auth, create_auth_token_chat,
    bot_uid, ToKen, region
)
import random

def get_random_color():
    colors = [
        "FF0000",
        "00FF00",
        "0000FF",
        "FFFF00",
        "FF00FF",
        "00FFFF",
        "FF66CC",
        "FFD700"
    ]
    return random.choice(colors)


async def MaiiiinE():
    global bot_uid, ToKen, region

    Uid = os.environ.get("NAHID_BOT_UID") or os.environ.get("BOT_UID") or os.environ.get("PRN_BOT_UID") or ""
    Pw = os.environ.get("NAHID_BOT_PASSWORD") or os.environ.get("BOT_PASSWORD") or os.environ.get("PRN_BOT_PASSWORD") or ""
    REGION_PREF = (os.environ.get("NAHID_REGION") or os.environ.get("REGION") or os.environ.get("PRN_REGION") or "BD").strip().upper()
    if not Uid or not Pw:
        log("ERROR", "UID/Password নেই — panel থেকে Accounts সেভ করুন অথবা env সেট করুন (NAHID_BOT_UID / NAHID_BOT_PASSWORD)")
        return

    print_banner()
    log("INFO", "লগইন প্রক্রিয়া শুরু হচ্ছে ...")
    log("INFO", f"লক্ষ্য অঞ্চল: {REGION_PREF}")

    try:
        result = await core.do_login(Uid, Pw, REGION_PREF)
    except Exception as e:
        log("ERROR", f"লগইন সমস্যা: {e}")
        return

    if not result:
        log("ERROR", "লগইন ব্যর্থ হয়েছে।")
        await asyncio.sleep(10)
        return

    bot_core.bot_uid = result["bot_uid"]
    bot_core.ToKen = result["token"]
    bot_core.region = result["region"]

    key = result["key"]
    iv = result["iv"]
    timestamp = result["timestamp"]
    online_ip = result["online_ip"]
    online_port = result["online_port"]
    chat_ip = result["chat_ip"]
    chat_port = result["chat_port"]
    acc_name = result["account_name"]
    clan_id = result.get("clan_id")
    clan_data = result.get("clan_data")

    # FINAL PREMIUM STATUS DISPLAY
    os.system("clear")

    RESET = "\033[0m"
    CYAN = "\033[1;36m"
    GREEN = "\033[1;32m"
    PURPLE = "\033[1;35m"

    print(PURPLE + "╔" + "═" * 58 + "╗" + RESET)
    print(CYAN + r"""NAHID-YT""" + RESET)
    print(PURPLE + "╚" + "═" * 58 + "╝" + RESET)

    print_box("ACCOUNT INFORMATION", [
        f"UID          : {result['bot_uid']}",
        f"NAME         : {acc_name}",
        f"REGION       : {result['region']}",
        f"CLAN ID      : {clan_id or 'None'}",
        f"CHAT SERVER  : {chat_ip}:{chat_port}",
        f"GAME SERVER  : {online_ip}:{online_port}",
    ], GREEN)

    print_box("BOT STATUS", [
        "LOGIN SUCCESSFUL",
        "SERVER F*CKED",
        "TCP CONNECTION INITIALIZING",
    ], PURPLE)

    log("INFO", "অথেনটিকেশন টোকেন তৈরি করা হচ্ছে ...")

    ChatAutH = create_auth_token_chat(
        int(result["bot_uid"]), result["token"],
        int(timestamp), key, iv
    )
    OnlineAutH, _ = build_ob56_online_auth(
        int(result["bot_uid"]), result["token"],
        int(timestamp), key, iv
    )

    log("OK", "অথেনটিকেশন টোকেন তৈরি হয়েছে।")

    log("WAIT", "চ্যাট সার্ভারের সাথে সংযোগ স্থাপন করা হচ্ছে ...")
    ready_event = asyncio.Event()

    t1 = asyncio.create_task(
        TcPChaT(
            chat_ip, chat_port, ChatAutH, key, iv,
            ready_event, result["region"],
            clan_id=clan_id,
            clan_data=clan_data,
        )
    )

    await ready_event.wait()
    log("OK", "চ্যাট সার্ভার সংযোগ সফল হয়েছে।")

    await asyncio.sleep(1)

    log("WAIT", "অনলাইন সার্ভারের সাথে সংযোগ স্থাপন করা হচ্ছে ...")

    t2 = asyncio.create_task(
        TcPOnLine(online_ip, online_port, key, iv, OnlineAutH)
    )

    print()
    print("═" * 70)
    print(render('TCP STARTING', colors=['green', 'white'], align='center'))
    print("═" * 70)
    print_line("Owner", "riduu (ridoy)")
    print_line("Region", result['region'])
    print_line("Bot UID", result['bot_uid'])
    print_line("Name", acc_name)
    print_line("Clan", str(clan_id) if clan_id else "None")
    print_line("Status", "\033[38;2;57;255;136m● RUNNING — TCP CONNECTED\033[0m")
    print("═" * 70)

    await asyncio.gather(t1, t2)
    
    
# ─── NAHID RGB UI ─────────────────────────────────────────────
R = "\033[0m"
def _rgb(r, g, b):
    return f"\033[38;2;{r};{g};{b}m"

def log(level, message):
    styles = {
        "INFO":  (_rgb(0, 220, 255),   "ℹ"),
        "OK":    (_rgb(57, 255, 136),  "✔"),
        "WAIT":  (_rgb(255, 209, 102), "◌"),
        "WARN":  (_rgb(255, 140, 50),  "⚠"),
        "ERROR": (_rgb(255, 77, 109),  "✘"),
        "BOT":   (_rgb(255, 61, 154),  "★"),
        "NET":   (_rgb(120, 160, 255), "⇄"),
        "AUTH":  (_rgb(255, 215, 0),   "🔑"),
        "CHAT":  (_rgb(200, 120, 255), "💬"),
    }
    color, icon = styles.get(level, (_rgb(240, 240, 255), "•"))
    ts = time.strftime("%H:%M:%S")
    print(f"{_rgb(110,110,130)}[{ts}]{R} {color}{icon} {level:<5}{R} │ {message}")


def print_banner():
    line = f"{_rgb(255,61,154)}{'═' * 62}{R}"
    print(line)
    try:
        print(render("RIDUU", colors=["cyan", "magenta"], align="center"))
        print(render("TCP", colors=["yellow", "red"], align="center"))
    except Exception:
        print(f"{_rgb(0,240,255)}{'NAHID'.center(62)}{R}")
        print(f"{_rgb(255,61,154)}{'PREMIUM TCP BOT'.center(62)}{R}")
    print(line)
    print(f"{_rgb(255,209,102)}★ EVO · TEAM · MATCH · AI ★{R}".center(72))
    print(f"{_rgb(167,139,250)}© riduu  ·  @riduu69x ·  @riduuxyz{R}".center(80))
    print(line)


def print_box(title, lines, color=None):
    width = 60
    c = color or _rgb(167, 139, 250)
    print(f"\n{c}┌{'─' * width}┐{R}")
    print(f"{c}│{R} {_rgb(0,240,255)}{title.center(width - 1)}{R}{c}│{R}")
    print(f"{c}├{'─' * width}┤{R}")
    for i, line in enumerate(lines):
        tone = _rgb(57, 255, 136) if i % 2 == 0 else _rgb(255, 209, 102)
        print(f"{c}│{R} {tone}{line:<{width - 1}}{R}{c}│{R}")
    print(f"{c}└{'─' * width}┘{R}")


def print_line(title, value, icon="➤"):
    print(
        f"  {_rgb(0,240,255)}{icon}{_rgb(200,120,255)} {title:<14}{R} : "
        f"{_rgb(255,209,102)}{value}{R}"
    )



async def StarTinG():
    attempt = 0

    while True:
        attempt += 1

        try:
            log("BOT", f"সেশন #{attempt} শুরু হচ্ছে")
            await asyncio.wait_for(MaiiiinE(), timeout=7 * 60 * 60)
            # MaiiiinE returned early (login fail / missing creds) — wait before retry
            log("WAIT", "১০ সেকেন্ড পর আবার চেষ্টা ...")
            await asyncio.sleep(10)

        except asyncio.TimeoutError:
            log("WARN", "সেশন শেষ হয়েছে। পুনরায় চালু হচ্ছে ...")
            await asyncio.sleep(3)

        except KeyboardInterrupt:
            log("WARN", "বট বন্ধ করা হয়েছে।")
            sys.exit(0)

        except Exception as e:
            log("ERROR", f"সমস্যা: {e}")
            await asyncio.sleep(5)


if __name__ == '__main__':
    try:
        asyncio.run(StarTinG())
    except KeyboardInterrupt:
        print("\nবট বন্ধ করা হয়েছে।")
