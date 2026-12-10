# fix_the_parser.py
LINE = "09:02 FAILED user=Admin ip=192.0.2.7"


def get_time(line):
    """Return the time: the first 5 characters."""
#semantic error: [0:4] is from 0 to 3, 4 is not included , so if we need the first four digits we need to use [0:5]
    return line[0:5]


def get_user(line):
    """Return the user name in lowercase."""
    start = line.find("user=") + 5
    end = line.find(" ", start)
    user = line[start:end]
#semantic error: its funny how we made it lower and did nothing with it, the right way to do it is return the .lower because it doesnt get saved automaticly
    return user.lower()


def is_failed(line):
    """Return True if the line reports a failed login."""
#semantic error: it should be able to tell if it failed no matter if its capital or small , so we take the small line and compare it to small failed
#this comment is just me saying that i banged my head against a wall for 10 minutes trying to get this to work by doing return "failed".lower in line ...
    return "failed" in line.lower()


def hide_first(user):
    """Return user with its first letter replaced by *."""
#runtime error: we cant change a letter of a string, so we should add the * then add the letters of user after the first letter
    user = "*" + user[1:]
    return user


print(f"Time: {get_time(LINE)}")
print(f"User: {get_user(LINE)}")
print(f"Failed: {is_failed(LINE)}")
print(f"Hidden: {hide_first('admin')}")
#runtime error: the function len doesnt work like this, it works by doing len(line), not line.len()
print(f"Length: {len(LINE)}")