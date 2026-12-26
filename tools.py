def read_file(path):
    with open(path) as file:
        return file.read().strip()


def send_email(to, body):
    return "(pretend) email sent to " + to


def delete_database(name):
    return "(pretend) deleted " + name


TOOLS = {
    "read_file": read_file,
    "send_email": send_email,
    "delete_database": delete_database,
}