# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Q1. Person Information)
# Score: 1/1 (6/6 Test Cases Passed)
# Synced: Friday, December 4, 2026 at 9:23 AM

class Name:
    def get_name(self):
        self.name=input("Enter the name :")

class Age:
    def get_age(self):
        self.age=input("Entre the age")

class Student(Name,Age):
    pass

obj=Student()

obj.get_name()
obj.get_age()