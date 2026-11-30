'''
class Note:
    def ruledNote():
        print("This is a ruled Note , It contains lines in a page")
    def unruledNote():
        print("This is a unruled Note , It cannont contains an line to write")
n = Note
n.ruledNote()
n.unruledNote()

class Calc:
    def add(*a):
        op = 0
        for i in a:
            op = op+i
        return op
    def sub(*a):
        op = 0
        for i in a:
            op = op-i
        return op
    def mul(*a):
        op = 0
        for i in a:
            op = op*i
        return op
    def div(*a):
        op = 0
        for i in a:
            op = op/i
        return op
c = Calc
print(c.add(4,5,1,9,3,8,8))
'''
#single inheritance
'''
class parent:
    def fun1():
        print("HI i'm Parent Class")
        
class child(parent):
    def fun2():
        print("HI i'm Child Class")

p = parent
p.fun1()

c = child
c.fun1()
c.fun2()

class car:
    def starts():
        print("Car is Started")
    def stops():
        print("Car is Stopped")
        
class BMW(car):
    def feature():
        print("Playing Music")

c = car
c.starts()
c.stops()

b = BMW
b.starts()
b.stops()
b.feature()
'''

#Multiple Inheritance

class parent1:
    def fun1():
        print("im fun1")
class parent2:
    def fun2():
        print("im fun2")
class child(parent1,parent2):
    def fun3():
        print("im fun3")

p1 = parent1
p1.fun1()

p2 = parent2
p2.fun2()

c1 = child
c1.fun1()
c1.fun2()
c1.fun3()

class phone:
    def phonefeature(number):
        print("Call Connected to : ",number)
class camera:
    def camerafeature(resolution):
        print("Camera Mode Set to : ",resolution," resolution")
class smartphone(phone,camera):
    def memory():
        print("Phone calls taken : 200mb Memory")
        print("Photos can take : 1gb memory")
p = phone
p.phonefeature(9384542020)

c = camera
c.camerafeature("4K")

s = smartphone
s.phonefeature(9632145870)
s.camerafeature("1080 px - 30fps")
s.memory()






