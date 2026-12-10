'''
from abc import ABC , abstractmethod

class Shape(ABC):
    @abstractmethod
    def area():
        pass
    @abstractmethod
    def perimeter():
        pass

class Square(Shape):
    
    def area():
        a = int(input("Enter the length : "))
        return a**2
    
    def perimeter():
        a = int(input("Enter the length : "))
        return a*4

s = Square
print(s.area())

class calc:
    def __init__(self,a,b):
        self.a=a
        self.b=b
        print(self.a+self.b)
c = calc(12,85)
'''

class calc:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def add(self):
        print(self.a+self.b)
c = calc(12,85)
c.add()
















