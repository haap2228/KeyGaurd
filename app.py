"""
KeyGuard - A simple keylogger detection tool (beginner friendly)

What it does:
  1. Looks at every program (process) running on your computer.
  2. Checks each one against a few simple rules that keyloggers often match.
  3. Shows suspicious programs with a risk level and the reasons.
  4. Saves every scan in a small database so you can see the history.

NOTE: This tool only DETECTS. It does not record anything you type.
"""

import sqlite3
from datetime import datetime

import psutil
from flask import Flask, render_template

app = Flask(__name__)
DB_FILE = "scan_history.db"

# ---------------------------------------------------------------
# RULES USED FOR DETECTION (you can add more words to these lists)
# ---------------------------------------------------------------

# Rule 1: names of well-known keylogger programs (or words they contain)
KNOWN_KEYLOGGER_NAMES = [
    "keylog", "logkeys", "ardamax", "refog", "spyrix", "kidlogger",
    "revealer", "hookspy", "spyagent", "klogger", "elite keylogger",
]

# Rule 2: Python libraries commonly used to capture keystrokes
KEY_CAPTURE_LIBRARIES = ["pynput", "pyhook", "pyxhook"]

# Rule 3: folders where normal programs rarely run from
RISKY_FOLDERS = ["\\temp\\", "/tmp/", "\\downloads\\", "/downloads/"]


# ---------------------------------------------------------------
# DATABASE (SQLite - comes built into Python, nothing to install)
# ---------------------------------------------------------------

def init_db():
    conn = sqlite3.connect(DB_FILE)
    conn.execute(
        """CREATE TABLE IF NOT EXISTS scans (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               scan_time TEXT,
               total_programs INTEGER,
               suspicious_found INTEGER
           )"""
    )
    conn.commit()
    conn.close()


def save_scan(total, suspicious):
    conn = sqlite3.connect(DB_FILE)
    conn.execute(
        "INSERT INTO scans (scan_time, total_programs, suspicious_found) VALUES (?, ?, ?)",
        (datetime.now().strftime("%d-%m-%Y %H:%M:%S"), total, suspicious),
    )
    conn.commit()
    conn.close()


def get_history():
    conn = sqlite3.connect(DB_FILE)
    rows = conn.execute(
        "SELECT scan_time, total_programs, suspicious_found FROM scans ORDER BY id DESC LIMIT 20"
    ).fetchall()
    conn.close()
    return rows


# ---------------------------------------------------------------
# DETECTION LOGIC
# ---------------------------------------------------------------

def check_program(name, exe_path, command_line):
    """Gives a risk score and a list of reasons for ONE program."""
    score = 0
    reasons = []

    # everything we know about the program, in lowercase for easy matching
    all_text = (name + " " + exe_path + " " + command_line).lower()

    for bad_name in KNOWN_KEYLOGGER_NAMES:
        if bad_name in all_text:
            score += 3
            reasons.append("Name matches a known keylogger word: '" + bad_name + "'")
            break

    for library in KEY_CAPTURE_LIBRARIES:
        if library in all_text:
            score += 2
            reasons.append("Uses a key-capturing library: '" + library + "'")
            break

    for folder in RISKY_FOLDERS:
        if folder in exe_path.lower():
            score += 1
            reasons.append("Running from an unusual folder (Temp/Downloads)")
            break

    return score, reasons


def risk_level(score):
    if score >= 3:
        return "HIGH"
    if score == 2:
        return "MEDIUM"
    if score == 1:
        return "LOW"
    return "SAFE"


def scan_programs():
    """Goes through all running programs and returns the suspicious ones."""
    total = 0
    suspicious = []

    for proc in psutil.process_iter(["pid", "name", "exe", "cmdline"]):
        info = proc.info
        total += 1

        name = info["name"] or "unknown"
        exe_path = info["exe"] or ""
        command_line = " ".join(info["cmdline"] or [])

        score, reasons = check_program(name, exe_path, command_line)
        if score > 0:
            suspicious.append({
                "pid": info["pid"],
                "name": name,
                "path": exe_path or "Not available",
                "level": risk_level(score),
                "score": score,
                "reasons": reasons,
            })

    suspicious.sort(key=lambda p: p["score"], reverse=True)
    return total, suspicious


# ---------------------------------------------------------------
# WEB PAGES
# ---------------------------------------------------------------

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/scan")
def scan():
    total, suspicious = scan_programs()
    save_scan(total, len(suspicious))
    return render_template("result.html", total=total, suspicious=suspicious)


@app.route("/history")
def history():
    return render_template("history.html", rows=get_history())


@app.route("/awareness")
def awareness():
    return render_template("awareness.html")


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
