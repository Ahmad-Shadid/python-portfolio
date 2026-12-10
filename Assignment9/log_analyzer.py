#log_analyzer.py
ALERT_LIMIT = 3
LOG = """09:01 OK user=sara ip=192.0.2.5
09:02 FAILED user=admin ip=192.0.2.7
09:02 FAILED user=admin ip=192.0.2.7
09:03 FAILED user=root ip=192.0.2.7
09:04 OK user=omar ip=198.51.100.4
09:06 FAILED user=Sara ip=203.0.113.9
09:07 FAILED user=test ip=192.0.2.7
09:09 OK user=admin ip=192.0.2.5
09:12 FAILED user=guest ip=203.0.113.9
09:15 OK user=lina ip=198.51.100.8"""

def get_field(line, name):
    """returns the value after name=, up to the next space or the end"""
    tag = name + "="
    if tag not in line:
        return ""
    start = line.find(tag) + len(tag)
    end = line.find(" ", start)
    if end == -1:
        return line[start:]
    else:
        return line[start:end]

def get_status(line):
    """returns the second word of the line: OK or FAILED"""
    words = line.split()
    return words[1]

def count_status(status):
    """returns how many lines of LOG have this status"""
    total = 0
    for line in LOG.splitlines():
        if get_status(line) == status:
            total += 1
    return total

def show_summary():
    """prints Lines:, Failed:, and OK:"""
    lines = LOG.splitlines()
    print(f"Lines: {len(lines)}")
    print(f"Failed: {count_status('FAILED')}")
    print(f"OK: {count_status('OK')}")

def search(keyword):
    """prints every matching line with its number, then Matches:"""
    matches = 0
    number = 1
    for line in LOG.splitlines():
        if keyword.lower() in line.lower():
            print(f"{number}: {line}")
            matches += 1
        number += 1
    print(f"Matches: {matches}")

def ip_report(ip):
    """prints time and user of each failure from ip, total, and ALERT if 3 or more"""
    failed = 0
    for line in LOG.splitlines():
        if get_status(line) == "FAILED" and get_field(line, "ip") == ip:
            words = line.split()
            time = words[0]
            user = get_field(line, "user")
            print(f"{time} {user}")
            failed += 1

    print(f"Failed logins from {ip}: {failed}")
    if failed >= ALERT_LIMIT:
        print("ALERT: possible password guessing.")

def mask(word):
    """returns first and last letters with * between them, or only * if 2 or fewer"""
    if len(word) <= 2:
        return "*" * len(word)
    else:
        return word[0] + "*" * (len(word) - 2) + word[-1]

def show_masked():
    """prints the whole LOG with every user name masked"""
    for line in LOG.splitlines():
        user = get_field(line, "user")
        masked = mask(user)
        print(line.replace(f"user={user}", f"user={masked}"))

def show_menu():
    """prints the title and the five menu lines"""
    print("AUTH LOG ANALYZER")
    print("1. Summary")
    print("2. Search")
    print("3. IP report")
    print("4. Masked log")
    print("q. Quit")

show_menu()
choice = ""

while choice != "q":
    choice = input("Choice: ").strip().lower()
    if choice == "1":
        show_summary()
    elif choice == "2":
        keyword = input("Keyword: ").strip()
        search(keyword)
    elif choice == "3":
        ip = input("IP: ").strip()
        ip_report(ip)
    elif choice == "4":
        show_masked()
    elif choice == "q":
        print("Bye.")
    else:
        print("Unknown choice.")
