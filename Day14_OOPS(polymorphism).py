
#Hierarchical Inheritance

class cLang:
    def cfeatures():
        print(" ---------  C Features  ---------")
        print("Dynamic Memory Allocation")
        print("It is a Structured Language")
        print("We can use it for game development , Embedded Systems \n")
    def cdisadv():
        print(" ---------  C Disadvantage  ---------")
        print("It has no OOPs")
        print("No Code Resuability")
        print("Platform Dependent \n")
        
class javaLang(cLang):
    def javafeatures():
        print(" ---------  Java Features  ---------")
        print("We have OOPS for code security")
        print("Code Resuability")
        print("Platform Independent")
        print("Good Support in Backend \n")
    def javadisadv():
        print(" ---------  Java Disadvantage  ---------")
        print("Takes More Lines to do an Operations")
        print("Less speed to Solve problems \n")
        
class pyLang(cLang):
    def pyfeatures():
        print(" ---------  Python Features  ---------")
        print("Simple code")
        print("Easy to learn")
        print("More Modules / Extensive Libraries")
        print("Working on versatile Domains \n")
    def pydisadv():
        print(" ---------  Python Disadvantage  ---------")
        print("No Code Security")
        print("Less speed to solve prblms \n")



c = cLang
c.cfeatures()
c.cdisadv()

j = javaLang
j.cfeatures()
j.cdisadv()
j.javafeatures()
j.javadisadv()

p = pyLang
p.cfeatures()
p.cdisadv()
p.pyfeatures()
p.pydisadv()

#Hybrid Inheritance

class Person:
    def personFun(name):
        print(f"Hi I'm {name}")

class Student(Person):
    def stdFun():
        print("I'm Currently studying MBA")

class Position1(Person):
    def p1Fun():
        print("I'm Working as a Team Lead")

class Position2(Person):
    def p2Fun():
        print("I'm Working as a S/w Developer")
        
class Employee(Position1,Position2):
    def empFun():
        print("I'm Working in ABC company")

print("Person class------------------------------------\n")
ob1 = Person
ob1.personFun("Mounika")

print("Student class------------------------------------\n")
ob2 = Student
ob2.personFun("Mounika")
ob2.stdFun()

print("Position 1 class------------------------------------\n")
ob3 = Position1
ob3.personFun("Mounika")
ob3.p1Fun()

print("Position 2 class------------------------------------\n")
ob4 = Position2
ob4.personFun("Mounika")
ob4.p2Fun()

print("Employee class------------------------------------\n")
ob5 = Employee
ob5.personFun("Mounika")
ob5.p1Fun()
ob5.p2Fun()
ob5.empFun()

#Function Overloading
class Calculation:
    def addition(self,a=0,b=0,c=0):
        print(f"value of a = {a} , b = {b} , c = {c}")
        print("The Output is : ",a+b+c)
    def subtraction(self,a=0,b=0,c=0):
        print(f"value of a = {a} , b = {b} , c = {c}")
        print("The Output is : ",a-b-c)
a=Calculation()
a.addition(12)
a.addition(12,12)
a.addition(12,12,12)
a.subtraction(10)
a.subtraction(10,10)
a.subtraction(10,10,10)

#Operator Overloading

print(10+20)
print("hi" + "hello")

#Function Overriding
import math
class AreaCalc:
    def perimeter(a=0,b=0):
        pass
    def area(a=0,b=0):
        pass
    
class Circle(AreaCalc):
    def perimeter(a=0,b=0):
        x = 2*(math.pi)*a
        return x
    def area(a=0,b=0):
        x = (math.pi)*(a*a)
        return x

c = Circle
print(c.perimeter(2))
print(c.area(2))

class Rectangle(AreaCalc):
    def perimeter(a=0,b=0):
        x = 2*(a+b)
        return x
    def area(a=0,b=0):
        x = a*b
        return x        

r = Rectangle
print(r.perimeter(2,5))
print(r.area(2,5))

class Square(AreaCalc):
    def perimeter(a=0,b=0):
        x = 4*a
        return x
    def area(a=0,b=0):
        x = a*a
        return x 

r = Square
print(r.perimeter(2))
print(r.area(2))
















        
