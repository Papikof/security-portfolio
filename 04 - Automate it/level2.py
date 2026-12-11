# LEVEL 2: Count failed logins by USERNAME
# Rule: do NOT look at count_users.py. Write the code under each comment.

# 1. Grab the Counter tool from the toolbox
from collections import Counter

# 2. Make an empty bag for usernames
failed_users =[]

# 3. Open auth.log (nickname it f)
with open("auth.log") as f:
#    4. For every line in the file...
        for line in f:
#        5. IF the line says "Failed password"...
            if "Failed password" in line:
#            6. Chop the line into lockers (words)
                words = line.split()
#            7. Grab locker 8 (the username) and drop it in the bag
                failed_users.append(words[8])
counts = Counter(failed_users)

# 8. Loop is done (back to the left!): tally the bag


# 9. Print the total number of failed logins
print(f"Total failed logins: {len(failed_users)}")


# 10. Print a title: "Top targeted usernames:"
print("Top suspected usernames")
for account,hits in counts.most_common(3):

# 11. For each (user, count) pair in the top 3...
#     12. print them like:  root: 11 failed logins
 print(f"{account}:{hits} failed logins")