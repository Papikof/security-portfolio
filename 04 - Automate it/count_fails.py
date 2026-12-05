from collections import Counter
failed_ips=[] 
with open("auth.log") as f:
    for line in f:
        if "Failed password" in line:
            words = line.split()
            failed_ips.append(words[10])
counts = Counter(failed_ips)
print(f"Total failed logins: {len(failed_ips)}")
print("Top attackers:")
for ip, n in counts.most_common(3):
    print(f"{ip}: {n} failed logins")