# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 3 (Q.3 Vehicle System)
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Thursday, December 3, 2026 at 10:03 AM

class Vehicle:
    def start(self,name):
        print(f"{name} is starting")

class Car(Vehicle):
    pass

class Bike(Vehicle):
    pass

obj1 =Car()
obj2=Bike()

obj1.start("Car")
obj2.start("Bike")
