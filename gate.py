#from gate import decide
import json
import os
from datetime import datetime
from tools import TOOLS

with open("rules.json") as file:
    RULES = json.load(file)

def decide(tool, args):
    rule = RULES.get(tool, "block")
    if rule == "block":
        return "block"
    if tool == "read_file":
        allowed = os.path.realpath("notes")
        path = os.path.realpath(args.get("path", ""))
        if not path.startswith(allowed + os.sep):
            return "block"
    if tool == "send_email":
        to = args.get("to", "")
        if to.endswith("@mycompany.com") and to.count("@") == 1:
            return "allow"
    return rule


def log(tool, args, decision):
    entry = {
        "time": datetime.now().isoformat(timespec="seconds"),
        "tool": tool,
        "args": args,
        "decision": decision,
    }
    with open("log.jsonl", "a") as file:
        file.write(json.dumps(entry) + "\n")
def ask_human(tool, args):
    print()
    print("APPROVAL NEEDED")
    print("Tool:", tool)
    print("Details:", args)
    answer = input("Allow this? Type yes or no: ")
    return answer.strip().lower() == "yes"


def handle(tool, args):
    decision = decide(tool, args)
    if decision == "ask_human":
        if ask_human(tool, args):
            decision = "approved"
        else:
            decision = "denied"
    log(tool, args, decision)
    return decision in ("allow", "approved")

def call_tool(tool, args):
    if not handle(tool, args):
        return "STOPPED by supergates"
    try:
        return TOOLS[tool](**args)
    except Exception as error:
        return "ERROR: " + str(error)