# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 2 (Valid Integer Input (ValueError))
# Score: 1/1 (3/3 Test Cases Passed)
# Synced: Friday, December 18, 2026 at 9:38 AM

age = int(input("Enter the age :"))

try:
    if age >=0:
        print(age)
    else:
        raise ValueError
    
except ValueError:
    print("Invalid input! please enter a valid number")

