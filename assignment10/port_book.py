#port_book.py
#this program looks up network ports and tracks known and unknown ones

SERVICES = {22: "ssh", 25: "smtp", 53:"dns", 80: "http", 443: "https"}

def describe(port):
    """returns the service name for the port or unknown if it doesnt exist"""
    return SERVICES.get(port, "unknown")

known = []
unknown = []
entry = ""

while entry != "done":
    entry = input("Port (or done): ").strip()
    if entry == "done":
        break
    if not entry.isdecimal():
        print("Not a number.")
    else:
        port = int(entry)
        name = describe(port)
        print(f"{port}: {name}")
        if name == "unknown":
            unknown.append(port)
        else:
            known.append(port)

print(f"Known: {len(known)}, Unknown: {len(unknown)}")
print(f"Unknown ports: {sorted(unknown)}")
