# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Smart Device Hierarchy (Multilevel + Multiple))
# Score: Submitted (Evaluation Completed)
# Synced: Friday, December 11, 2026 at 9:27 AM

class Device:
    def power_on(self):
        print("Device is on")
class Phone(Device):
    def cell(self):
        print("Making a call")
class Fitness_tracker:
    def track_steps(self):
        print("counting steps")
class Smart_watch(Phone,Fitness_tracker):
    def show_time(self):
        print("showing time")

obj=Smart_watch()
obj.power_on()
obj.cell()
obj.track_steps()
obj.show_time()

