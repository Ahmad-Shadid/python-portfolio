#ip_counter.py
#this program counts how many times each IP address appears

def count_ips(ips):
    """returns a dictionary for each ip and how many times it has appeared"""
    counts = {}
    for ip in ips:
        if ip not in counts:
            counts[ip] = 1
        else:
            counts[ip] += 1
    return counts

def most_frequent(counts):
    """returns a tuple for the ip that appeared the most (and how many times it did)"""
    most_ip = ""
    most_count = 0
    for ip in sorted(counts):
        if counts[ip] > most_count:
            most_ip = ip
            most_count = counts[ip]
    return most_ip, most_count

line = input("IP addresses: ")
ips = line.split()

if len(ips) == 0:
    print("No addresses.")
else:
    counts = count_ips(ips)
    print(f"Total: {len(ips)}")
    print(f"Unique: {len(counts)}")
    for ip in sorted(counts):
        print(f"{ip}: {counts[ip]}")
    top_ip, top_count = most_frequent(counts)
    print(f"Most frequent: {top_ip} ({top_count})")
