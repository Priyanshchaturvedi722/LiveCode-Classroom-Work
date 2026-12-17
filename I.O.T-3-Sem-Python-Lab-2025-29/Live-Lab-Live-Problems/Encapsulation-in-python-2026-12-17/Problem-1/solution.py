# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Create a Student class with a private variable __marks)
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Thursday, December 17, 2026 at 10:09 AM

class Student:
    def __init__(self,name,marks):
        self.name =name
        self.__marks=marks
    
    def get_marks(self):
        return self.__marks

    def set_marks(self,marks):
        if (marks>=0 and marks<=100):
           self.__marks=marks
        else:
            print("invalid marks")

obj =Student("Aarav",29)

print(obj.get_marks())

obj.set_marks(90)
print(obj.get_marks())

