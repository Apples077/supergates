import json

with open("rules.json") as file:
    RULES = json.load(file)

def decide(tool):
    return   RULES.get(tool,"block")


checks = [
    ("read_file", "allow"),
    ("send_email", "ask_human"),
    ("delete_database", "block"),
    ("hack_server", "block"),
]

for tool, expected in checks:
    got = decide(tool)
    print("PASS" if got == expected else "FAIL", tool, "->", got)