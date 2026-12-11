from collections import Counter
failed_users = []
with open("auth.log") as f:
    for line in f:
        if "Failed password" in line:
            words = line.split()
            failed_users.append(words[8])
counts = Counter(failed_users)
print(f"Total failed logins: {len(failed_users)}")
print("Top targeted usernames:")
for user, n in counts.most_common(3):
    print(f"{user}: {n} failed logins")

