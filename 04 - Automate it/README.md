# Mission 4: Automate It (Failed Login Counter)

## What it does
A Python script that reads a Linux server's SSH login log (`auth.log`), finds every **failed** login, and counts the failures per IP address. It reports the total number of failed attempts and the **top 3 attacking IPs**, so an analyst can see at a glance who is trying to break in.

It follows the same pipeline most security automation uses:

**Read → Filter → Extract → Count → Report**

| Step | Line(s) | What happens |
|---|---|---|
| Read | `with open("auth.log")` / `for line in f` | Walk through the log one line at a time |
| Filter | `if "Failed password" in line` | Keep only failed logins, so normal successful logins aren't flagged as attackers (no false positives) |
| Extract | `words = line.split()` / `words[10]` | Split the line into words; the IP address is word 10 |
| Count | `Counter(failed_ips)` | Count how many times each IP failed (runs once, after the loop finishes) |
| Report | `most_common(3)` | Print the total and the top 3 attackers |

## Output
```
Total failed logins: 16
Top attackers:
203.0.113.50: 8 failed logins
198.51.100.7: 4 failed logins
192.0.2.99: 3 failed logins
```

## How I tested it
- Ran it against a 20-line sample `auth.log` that mixes failed and successful logins.
- Compared the output to a hand-counted answer key (16 failures: 8, 4, 3 and 1). The output matched exactly.
- Checked that the successful login (`Accepted password`) was **not** counted.
- Ran it in PyCharm (Python 3.11).

## What I'd add next
- **Record:** save each run's results to a file with a timestamp, to build a history of attacks over time.
- **Block:** automatically add IPs over a failure threshold (for example, 5+) to a firewall blocklist.
- **Alert:** send a notification (email or chat message) when an IP crosses the threshold, so an analyst sees it right away.

## What I learned
- `len()` answers "how many?" while `[index]` answers "which one?" (lists start at 0, so `words[10]` is the 11th word).
- Indentation decides when a line runs: indented under a loop = runs every time; back to the left = runs once, after the loop is done.
- Filtering matters in security: without it, normal activity gets reported as an attack.
