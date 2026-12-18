# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Safe Division (ZeroDivisionError))
# Score: 0.75/1 (3/4 Test Cases Passed)
# Synced: Friday, December 18, 2026 at 9:28 AM

num1=int(input("Enter the first number:"))
num2=int(input("Enter the second number"))

div=num1/num2
try:
    if(num2==0):
        raise ZeroDivisionError
    else:
        print(num1/num2)
except ZeroDivisionError:
    print("Cannot divide by zero")

