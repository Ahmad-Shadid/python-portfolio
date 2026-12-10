# username_policy.py
# this program checks if the username is good or not

MIN_LENGTH = 3
MAX_LENGTH = 12

def clean(username):
    """returns it stripped and in lowercase"""
    return username.lower().strip()

def bad_character(username):
    """returns the first character that is not a letter, a digit, or _, or empty string"""
    for character in username:
        if not character.isalnum() and character != "_":
            return character
    return ""

def policy_problem(username):
    """returns the first problem: length, first character letter, then bad character"""
    if len(username) < MIN_LENGTH or len(username) > MAX_LENGTH:
        return "length must be 3 to 12."

    if not username[0].isalpha():
        return "it must start with a letter."

    bad = bad_character(username)
    if bad != "":
        return f"the character {bad} is not allowed."

    return ""

username = input("New username: ")
username = clean(username)
problem = policy_problem(username)

if problem == "":
    print(f"Accepted [{username}].")
else:
    print(f"Rejected [{username}]: {problem}")

#assignment 9 bronze tier took me 2 hours :( ... i had a low of issues but i THINK the programs should be working now.