from gate import decide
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
   
    print("PASS" if got == expected else "FAIL", tool, args, "->", got)

import os
from gate import log

open("log.jsonl", "a").close()
before = os.path.getsize("log.jsonl")
log("log_test", {}, "block")
after = os.path.getsize("log.jsonl")
print("PASS" if after > before else "FAIL", "log is saved to the file")
