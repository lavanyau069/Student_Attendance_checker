# Student Attendance Program

students = [
    {"name": "Anandh", "gender": "Boy", "type": "Day Scholar"},
    {"name": "Arun Kumar", "gender": "Boy", "type": "Hosteller"},
    {"name": "BalaSubramaniam", "gender": "Boy", "type": "Hosteller"},
    {"name": "Daniel Jacob", "gender": "Boy", "type": "Hosteller"},
    {"name": "Dhinesh", "gender": "Boy", "type": "Day Scholar"},
    {"name": "Dileep", "gender": "Boy", "type": "Day Scholar"},
    {"name": "Eniyan", "gender": "Boy", "type": "Hosteller"},
    {"name": "Gokul Raj", "gender": "Boy", "type": "Day Scholar"},
    {"name": "Gowri manohari", "gender": "Girl", "type": "Day Scholar"},
    {"name": "GowriShankar", "gender": "Boy", "type": "Day Scholar"},
    {"name": "Gowthami", "gender": "Girl", "type": "Day Scholar"},
    {"name": "Harikaran", "gender": "Boy", "type": "Hosteller"},
    {"name": "Jasmine", "gender": "Girl", "type": "Day Scholar"},
    {"name": "Kirstyal", "gender": "Girl", "type": "Hosteller"},
    {"name": "Lavanya", "gender": "Girl", "type": "Hosteller"},
    {"name": "libeka", "gender": "Girl", "type": "Hosteller"},
    {"name": "Mahabarathi", "gender": "Girl", "type": "Day Scholar"},
    {"name": "Mahendhiran", "gender": "Boy", "type": "Day Scholar"},
    {"name": "Manikandan", "gender": "Boy", "type": "Day Scholar"},
    {"name": "Mariyammal", "gender": "Girl", "type": "Day Scholar"},
    {"name": "Megala", "gender": "Girl", "type": "Hosteller"},
    {"name": "Mohankumar", "gender": "Boy", "type": "Day Scholar"},
    {"name": "Nithishkumar", "gender": "Boy", "type": "Day Scholar"},
    {"name": "Prabhakar", "gender": "Boy", "type": "Hosteller"},
    {"name": "Pradeepa", "gender": "Girl", "type": "Day Scholar"},
    {"name": "Raghu", "gender": "Boy", "type": "Day Scholar"},
    {"name": "Ravinath", "gender": "Boy", "type": "Hosteller"},
    {"name": "Rubavarashini", "gender": "Girl", "type": "Day Scholar"},
    {"name": "Santhakumar", "gender": "Boy", "type": "Day Scholar"},
    {"name": "Saravanan", "gender": "Boy", "type": "Hosteller"},
    {"name": "Sathish", "gender": "Boy", "type": "Day Scholar"},
    {"name": "Sekar", "gender": "Boy", "type": "Day Scholar"},
    {"name": "shankar", "gender": "Boy", "type": "Day Scholar"},
    {"name": "Sree devika", "gender": "Girl", "type": "Day Scholar"},
    {"name": "Suba", "gender": "Girl", "type": "Day Scholar"},
    {"name": "Vasuki", "gender": "Girl", "type": "Day Scholar"},
    {"name": "Vennila", "gender": "Girl", "type": "Day Scholar"},
]

attendance = {}

print("Enter Attendance (P/A):\n")

# Attendance Input
for student in students:
    status = input(f"{student['name']} ({student['type']}): ").upper()

    if status == "P":
        attendance[student['name']] = "Present"
    else:
        attendance[student['name']] = "Absent"

print("\n===== ATTENDANCE REPORT =====")

# Show Present Students only
print("\n--- Present Students ---")
for student in students:
    name = student["name"]

    if attendance[name] == "Present":
        print(
            name,
            "|", student["gender"],
            "|", student["type"],
            "|", attendance[name]
        )

# Show Absent Students fully
print("\n--- Absent Students ---")
for student in students:
    name = student["name"]

    if attendance[name] == "Absent":
        print(
            name,
            "|", student["gender"],
            "|", student["type"],
            "|", attendance[name]
        )

# Total Present & Absent
present_count = list(attendance.values()).count("Present")
absent_count = list(attendance.values()).count("Absent")

# Boys & Girls Count
boys_count = sum(1 for student in students if student["gender"] == "Boy")
girls_count = sum(1 for student in students if student["gender"] == "Girl")

# Day Scholar & Hosteller Count
day_scholar_count = sum(1 for student in students if student["type"] == "Day Scholar")
hosteller_count = sum(1 for student in students if student["type"] == "Hosteller")

# Present Counts
present_day_scholar_boys = 0
present_day_scholar_girls = 0
present_hosteller_boys = 0
present_hosteller_girls = 0

# Absent Counts
absent_day_scholar_boys = 0
absent_day_scholar_girls = 0
absent_hosteller_boys = 0
absent_hosteller_girls = 0

# Calculate Counts
for student in students:

    name = student["name"]
    gender = student["gender"]
    stype = student["type"]
    status = attendance[name]

    # PRESENT
    if status == "Present":

        if stype == "Day Scholar" and gender == "Boy":
            present_day_scholar_boys += 1

        elif stype == "Day Scholar" and gender == "Girl":
            present_day_scholar_girls += 1

        elif stype == "Hosteller" and gender == "Boy":
            present_hosteller_boys += 1

        elif stype == "Hosteller" and gender == "Girl":
            present_hosteller_girls += 1

    # ABSENT
    else:

        if stype == "Day Scholar" and gender == "Boy":
            absent_day_scholar_boys += 1

        elif stype == "Day Scholar" and gender == "Girl":
            absent_day_scholar_girls += 1

        elif stype == "Hosteller" and gender == "Boy":
            absent_hosteller_boys += 1

        elif stype == "Hosteller" and gender == "Girl":
            absent_hosteller_girls += 1

# Summary
print("\n===== SUMMARY =====")

print("\nTotal Present:", present_count)
print("Total Absent:", absent_count)

print("\nTotal Boys:", boys_count)
print("Total Girls:", girls_count)

print("\nTotal Day Scholars:", day_scholar_count)
print("Total Hostellers:", hosteller_count)

print("\n--- Present Details ---")
print("Present Day Scholar Boys:", present_day_scholar_boys)
print("Present Day Scholar Girls:", present_day_scholar_girls)
print("Present Hosteller Boys:", present_hosteller_boys)
print("Present Hosteller Girls:", present_hosteller_girls)

print("\n--- Absent Details ---")
print("Absent Day Scholar Boys:", absent_day_scholar_boys)
print("Absent Day Scholar Girls:", absent_day_scholar_girls)
print("Absent Hosteller Boys:", absent_hosteller_boys)
print("Absent Hosteller Girls:", absent_hosteller_girls)
