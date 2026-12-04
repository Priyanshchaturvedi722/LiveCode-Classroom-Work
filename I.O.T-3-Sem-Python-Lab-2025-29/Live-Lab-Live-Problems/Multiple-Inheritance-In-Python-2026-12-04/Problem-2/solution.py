# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 2 (Q2. Employee Skills)
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Friday, December 4, 2026 at 9:32 AM

class Programming:
    def python_skill(self):
        print(f"python is a great language to learn")

class Communication:
    def communication_skill(self):
        print(f"communication is a very important skill")

class Developer(Programming,Communication):
    pass

obj=Developer()

obj.python_skill()
obj.communication_skill()
