first_name = input("First Name: ").strip().title()
last_name = input("Last Name: ").strip().title()
age = int(input("Age: "))
prev_gpa = float(input("Previous GPA: "))
country = input("Nationality: ").strip().title()

full_name = first_name + " " + last_name
student_id = age * 100 + len(full_name)
gpa_percent = (prev_gpa / 4.0) * 100

if prev_gpa >= 3.0:
    status = "ADMITTED — Full Scholarship Eligible"
elif prev_gpa >= 2.0:
    status = "ADMITTED — Standard Entry"
else: 
    status = "REFERRED — Please contact admissions"

# Display registration summary
print("-" * 30)
print(f"Student ID: AiCE-{student_id}")
print(f"Nationality: {country}")
print(f"GPA: {prev_gpa:.2f}/4.0 ({gpa_percent:.1f}%)")
print(f"Status: {status}")
print("-" * 30)
print(f"Welcome to AiCE, {full_name}!")
