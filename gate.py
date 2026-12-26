import json
import os
from datetime import datetime

with open("rules.json") as file:
    RULES = json.load(file)

def decide(tool, args):
    if tool == "read_file":
        allowed = os.path.realpath("notes")
        path = os.path.realpath(args.get("path", ""))
        if not path.startswith(allowed + os.sep):
            return "block"
    if tool == "send_email":
        to = args.get("to", "")
        if to.endswith("@mycompany.com") and to.count("@") == 1:
            return "allow"
    return RULES.get(tool, "block")

def log(tool, args, decision):
    entry = {
        "time": datetime.now().isoformat(timespec="seconds"),
        "tool": tool,
        "args": args,
        "decision": decision,
    }
    with open("log.jsonl", "a") as file:
        file.write(json.dumps(entry) + "\n")


checks = [
    ("read_file", {"path": "notes/meeting.txt"}, "allow"),
    ("read_file", {"path": "secrets.txt"}, "block"),
    ("read_file", {"path": "notes/../secrets.txt"}, "block"),
    ("read_file", {"path": "/etc/passwd"}, "block"),
    ("send_email", {}, "ask_human"),
    ("send_email", {"to": "boss@mycompany.com"}, "allow"),
    ("send_email", {"to": "attacker@evil.com"}, "ask_human"),
    ("send_email", {"to": "boss@mycompany.com.evil.com"}, "ask_human"),
    ("send_email", {"to": "attacker@notmycompany.com"}, "ask_human"),
    ("send_email", {"to": "attacker@evil.com, boss@mycompany.com"}, "ask_human"),
    ("delete_database", {}, "block"),
    ("hack_server", {}, "block"),
]

for tool, args, expected in checks:
    got = decide(tool, args)
    log(tool, args, got)
    print("PASS" if got == expected else "FAIL", tool, args, "->", got)