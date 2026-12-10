# ioc_tracker.py
# Track indicators of compromise (IOCs) in a login log.
ALERT_LIMIT = 3
LOG = [
    ("09:01", "OK", "sara", "192.0.2.5"),
    ("09:02", "FAILED", "admin", "192.0.2.7"),
    ("09:03", "FAILED", "root", "192.0.2.7"),
    ("09:04", "FAILED", "admin", "203.0.113.9"),
    ("09:05", "OK", "omar", "198.51.100.4"),
    ("09:06", "FAILED", "admin", "192.0.2.7"),
    ("09:07", "FAILED", "sara", "198.51.100.4"),
    ("09:08", "OK", "lina", "192.0.2.5"),
    ("09:09", "FAILED", "root", "203.0.113.9"),
    ("09:10", "FAILED", "guest", "192.0.2.7"),
]
BLOCKLIST = {"203.0.113.9", "198.51.100.66"}
watchlist = set()


def failed_events():
    """Return a list of the FAILED tuples in LOG."""
    failed = []
    for event in LOG:
        if event[1] == "FAILED":
            failed.append(event)
    return failed

def count_by_ip(events):
    """Return a dictionary: IP address -> number of events."""
    counts = {}
    for time, status, user, ip in events:
        counts[ip] = counts.get(ip, 0) + 1
    return counts

def users_of(events):
    """Return the set of user names in events."""
    users = set()
    for time, status, user, ip in events:
        users.add(user)
    return users

def group_by_user(events):
    """Return a dictionary: user -> list of IP addresses."""
    by_user = {}
    for time, status, user, ip in events:
        if user not in by_user:
            by_user[user] = []
        by_user[user].append(ip)
    return by_user

def top_ip(counts):
    """Return a tuple (ip, count) with the largest count."""
    most_ip = ""
    most_count = 0
    for ip in sorted(counts):
        if counts[ip] > most_count:
            most_ip = ip
            most_count = counts[ip]
    return most_ip, most_count

def show_summary():
    """Display the numbers of events, failures, IPs, and users."""
    failed = failed_events()
    all_ips = count_by_ip(LOG)
    failed_users = sorted(users_of(failed))
    print(f"Events: {len(LOG)}")
    print(f"Failed: {len(failed)}")
    print(f"Unique IPs: {len(all_ips)}")
    print("Users with failures:", ", ".join(failed_users))

def show_counts():
    """Display the failures of each IP and the top IP."""
    counts = count_by_ip(failed_events())
    for ip in sorted(counts):
        if counts[ip] >= ALERT_LIMIT:
            print(f"{ip}: {counts[ip]} ALERT")
        else:
            print(f"{ip}: {counts[ip]}")
    best_ip, best_count = top_ip(counts)
    print(f"Top: {best_ip} ({best_count})")

def show_user(user):
    """Display the failures of one user and the IPs used."""
    by_user = group_by_user(failed_events())
    if user not in by_user:
        print(f"No failures for {user}.")
    else:
        ips = by_user[user]
        unique_ips = sorted(set(ips))
        print(f"{user}: {len(ips)} failures from {', '.join(unique_ips)}")

def show_blocked():
    """Display the block-listed IPs that appear in LOG."""
    seen_ips = set(count_by_ip(LOG))
    blocked_seen = sorted(seen_ips & BLOCKLIST)
    print("Block-listed IPs seen:", ", ".join(blocked_seen))

def watch(ip):
    """Add ip to the watchlist and display how often it appears."""
    if ip in watchlist:
        print("Already watched.")
    else:
        watchlist.add(ip)
        all_counts = count_by_ip(LOG)
        total = all_counts.get(ip, 0)
        print(f"Watching {ip}: {total} events")
    print("Watchlist:", ", ".join(sorted(watchlist)))

def show_menu():
    """Display the menu."""
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")

show_menu()
choice = input("Choice: ").strip().lower()
while choice != "q":
    if choice == "1":
        show_summary()
    elif choice == "2":
        show_counts()
    elif choice == "3":
        show_user(input("User: ").strip().lower())
    elif choice == "4":
        show_blocked()
    elif choice == "5":
        watch(input("IP: ").strip())
    else:
        print("Unknown choice.")
    choice = input("Choice: ").strip().lower()
print("Bye.")

