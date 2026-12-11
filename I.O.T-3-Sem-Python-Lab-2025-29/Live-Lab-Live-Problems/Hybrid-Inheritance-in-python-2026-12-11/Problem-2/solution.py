# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 2 (Shape Area & Color (Combining Independent Features))
# Score: 0.8/1 (4/5 Test Cases Passed)
# Synced: Friday, December 11, 2026 at 10:07 AM

class Shape:
    def __init__(self,name):
        self.name=name
    def describe(self):
        return f"This is a {name}"
class Rectangle(Shape):
    def __init__(self,name,width,height):
        Shape.__init__(self,name)
        self.width=width
        self.height=height
    def area(self):
        return self.width*self.height
class Color:
    def __init__(self,color):
        self.color=color
    def get_color(self):
        return self.color
class colored_rectangle(Rectangle,Color):
    def __init__(self,name,weidth,height,color):
        Rectangle.__init__(self,name,weidth,height)
        color.__init__(self,color)

box=colored_rectangle("REctangle",5,9,"red")


