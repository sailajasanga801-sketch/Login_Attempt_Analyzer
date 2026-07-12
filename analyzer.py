import pandas as pd

# Read the login log file
data = pd.read_csv("login_logs.csv")

# Display all login records
print("===== LOGIN ATTEMPT ANALYZER =====")
print(data)
total = len(data)
print("Total Login Attempts:", total)
success = len(data[data["Status"] == "Success"])
print("Successful Logins:", success)
failed = len(data[data["Status"] == "Failed"])
print("Failed Logins:", failed)
failed_users = data[data["Status"] == "Failed"]["Username"].value_counts()

print("\nSuspicious Users:")
print(failed_users[failed_users > 2])

import matplotlib.pyplot as plt

labels = ["Success", "Failed"]
values = [success, failed]

plt.pie(values, labels=labels, autopct="%1.1f%%")
plt.title("Login Attempt Analysis")
plt.show()
plt.figure()

plt.bar(labels, values)

plt.title("Login Attempts")

plt.xlabel("Status")

plt.ylabel("Count")

plt.show()