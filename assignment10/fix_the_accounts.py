# fix_the_accounts.py
EVENTS = [("sara", "OK"), ("admin", "FAILED"), ("root", "FAILED"),
          ("admin", "FAILED"), ("sara", "FAILED"), ("admin", "OK"),
          ("omar", "OK")]


def count_failures(events):
    """Return a dictionary: user -> number of failed logins."""
    counts = {}
    for user, status in events:
#semantic error: when we put counts = {} in the for loop it will be set to it again every time the for loop works , so we should put it before the loop
        if status == "FAILED":
#runtime error: the first time a user fails its not in counts, so searching for it results in an error, we should use counts.get 
            counts[user] = counts.get(user, 0) + 1
    return counts


def locked_users(counts, limit=2):
    """Return a sorted list of users with at least limit failures."""
    locked = []
    for user in counts:
#semantic error: we need the counts to include the limit , so we use >= instead of >
        if counts[user] >= limit:
            locked.append(user)
#semantic error here and it becomes a runtime error in line 41: lock.sort() sorts the original but this function will return none, so we need to use sorted(locked)
    return sorted(locked)


def all_users(events):
    """Return the set of every user in events."""
    users = set()
    for event in events:
#semantic error: index 1 is the status, the name is index 0, so this will print OK istead of omar in the end
        users.add(event[0])
    return users


counts = count_failures(EVENTS)
for user in sorted(counts):
    print(f"{user}: {counts[user]} failed")
print("Locked:", ", ".join(locked_users(counts)))
users = all_users(EVENTS)
print("Users:", len(users))
print("Never failed:", ", ".join(sorted(users - set(counts))))