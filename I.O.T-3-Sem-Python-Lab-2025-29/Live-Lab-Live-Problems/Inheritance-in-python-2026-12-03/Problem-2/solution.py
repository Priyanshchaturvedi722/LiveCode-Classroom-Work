# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 2 (Q2. Student Information)
# Score: 0.83/1 (5/6 Test Cases Passed)
# Synced: Thursday, December 3, 2026 at 9:31 AM

class person:
    name="aarav"
    age=19

class student(person):
    roll_number=921
    course="cy-iot"
obj=student()

print(obj.name)
print(obj.age)
print(obj.roll_number)
print(obj.course)