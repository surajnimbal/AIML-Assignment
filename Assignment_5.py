# 19/02/2026 

#Student Data Manager : Store data for 5 students using dictionaries, print topper, class average, and assign grades.

students = {}

for i in range(5):
    name = input("Enter name: ")
    marks = int(input("Enter marks: "))
    students[name] = marks

topper = max(students, key=students.get)
avg = sum(students.values()) / len(students)

def grade(m):
    if m >= 90:
        return "A"
    elif m >= 75:
        return "B"
    else:
        return "C"

print("Topper:", topper)
print("Average:", round(avg, 2))

for name, marks in students.items():
    print(name, marks, grade(marks))