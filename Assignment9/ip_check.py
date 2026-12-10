#ip_check.py
#checks if the ip address is valid or not

def is_valid_part(part):
    """returns true if the value is only digits and 255 or less"""
    if part.isdecimal() and 0 <= int(part) <= 255:
        return True
    else:
        return False

def ip_problem(address):
    """returns the first problem found, or empty string if it works"""
    if address.count(".") != 3:
        return "it needs exactly 3 dots."

    parts = address.split(".")
    for part in parts:
        if part == "":
            return "a part is empty."
        if is_valid_part(part) != True:
            return f"{part} is not a number from 0 to 255."

    return ""

ip = input("IPv4 address: ").strip()
problem = ip_problem(ip)

if problem == "":
    print(f"{ip} is valid.")
else:
    print(f"Invalid: {problem}")