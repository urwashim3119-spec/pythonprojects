
import csv
import matplotlib.pyplot as plt



applications = []

with open("job-board-applications.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        applications.append(row)

print("Total applications:", len(applications))



clean_data = []
used_ids = []

for row in applications:
    app_id = row["application_id"]

    if app_id not in used_ids:
        clean_data.append(row)
        used_ids.append(app_id)

print("Applications after cleaning:", len(clean_data))




source_data = {}

for row in clean_data:
    source = row["source"].strip().lower()
    hired = row["hired"].strip().lower()

    if source == "":
        continue

    if source not in source_data:
        source_data[source] = [0, 0]

    source_data[source][0] += 1

    if hired == "yes":
        source_data[source][1] += 1

print("\nHIRE RATE BY SOURCE")

for source in source_data:
    total = source_data[source][0]
    hires = source_data[source][1]

    rate = (hires / total) * 100

    print(source, "=", round(rate, 2),
          "hires per 100 applications")



print("\nHIRE RATE BY ROLE")

role_data = {}

for row in clean_data:
    role = row["role_category"].strip().lower()
    source = row["source"].strip().lower()

    if source == "":
        continue

    key = (role, source)

    if key not in role_data:
        role_data[key] = [0, 0]

    role_data[key][0] += 1

    if row["hired"].strip().lower() == "yes":
        role_data[key][1] += 1

for key in role_data:
    total = role_data[key][0]
    hires = role_data[key][1]

    rate = (hires / total) * 100

    print(key, "=", round(rate, 2))




completed = [0, 0]
shortlisted = [0, 0]

for row in clean_data:

    try:
        steps = int(row["steps_done"])
    except:
        continue

    if steps < 0 or steps > 4:
        continue

    if steps == 4:
        group = 0
    else:
        group = 1

    completed[group] += 1

    if row["shortlisted"].strip().lower() == "yes":
        shortlisted[group] += 1

print("\nAPPLICATION COMPLETION RESULTS")

names = ["All 4 steps", "Fewer than 4 steps"]

for i in range(2):
    rate = shortlisted[i] / completed[i] * 100

    print(names[i])
    print("Applications:", completed[i])
    print("Shortlisted:", shortlisted[i])
    print("Shortlisting rate:", round(rate, 2), "%")




paid = [0, 0, 0]
unpaid = [0, 0, 0]

# [total applications, replied applications, total reply days]

for row in clean_data:

    stipend = float(row["stipend_inr_month"])

    reply = row["days_to_first_reply"].strip()

    if stipend > 0:
        group = paid
    else:
        group = unpaid

    group[0] += 1

    if reply != "":
        days = float(reply)

        if days >= 0:
            group[1] += 1
            group[2] += days

print("\nPAID VS UNPAID RESULTS")

for name, group in [("Paid", paid), ("Unpaid", unpaid)]:

    total = group[0]
    replied = group[1]
    total_days = group[2]

    average = total_days / replied
    no_reply = total - replied
    no_reply_rate = (no_reply / total) * 100

    print("\n", name)
    print("Total applications:", total)
    print("Average reply days:", round(average, 2))
    print("No reply:", no_reply)
    print("No reply percentage:", round(no_reply_rate, 2), "%")


#CREATING CHARTS :

sources = []
rates = []

for source in source_data:

    total = source_data[source][0]
    hires = source_data[source][1]

    rate = (hires / total) * 100

    sources.append(source)
    rates.append(rate)

plt.bar(sources, rates)

plt.title("Hire Rate by Application Source")
plt.xlabel("Application Source")
plt.ylabel("Hires per 100 Applications")

plt.tight_layout()
plt.savefig("hire_rate_chart.png")
plt.show()

print("\nAnalysis completed!")

