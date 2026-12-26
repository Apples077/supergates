#from gate import decide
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


