class Student:
    def __init__(self,name):
        self.name=name
    def greet(self):
        print(f"Hello,{self.name}")
s1=Student("kornana")
s2=Student("syamala")
s2.greet()        