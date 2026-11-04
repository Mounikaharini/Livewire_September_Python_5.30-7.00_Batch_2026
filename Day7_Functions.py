'''
def details():
    name = input("Enter Your Name :")
    course = input("Enter Your Course :")
    print(f""" ---- Welcome {name} ----
Your Registered Course : {course}
Course Status : Ongoing""")
details()


def add(a,b,c): #parameter
    print(a+b+c)
a = int(input("Enter The Number 1 : "))
b = int(input("Enter The Number 2 : "))
c = int(input("Enter The Number 3 : "))
add(a,b,c) #argument

def sub(a,b,c):
    return a-b-c
print(sub(3,2,1))
a = sub(3,2,1)
print(a)

#without parameter without return
def fun1():
    print("hello User !")
fun1()

#with parameter without return
def fun2(name):
    print(f"hello {name}!")
fun2("Mounika")

#without parameter with return
def fun3():
    return "hello User !"
print(fun3())

#with parameter with return
def fun4(name):
    return f"hello {name}!"
print(fun4("Mounika"))

#positional Argument
def table(n,end):
    for i in range(1,end+1,1):
        print(f"{n} x {i} = {i*n}")
table(5,10)

#Default Argument
def table(n=1,start=1,end=10):
    for i in range(start,end+1,1):
        print(f"{n} x {i} = {i*n}")
table()
table(5)
table(5,5)
table(5,1,20)

#keyword Argument
def table(n=1,start=1,end=10):
    for i in range(start,end+1,1):
        print(f"{n} x {i} = {i*n}")

table(n=2,end=20,start=11)
'''
#variable length argument - Type 1

def linearsearch(*a):
    flag = True
    key = 11
    for i in a:
        if i==key:
            flag = False
            return "Data Found"
    if flag:
        return "Data Not Found"
print(linearsearch(1,4,7,2,5,8,3,6,9))

#variable length argument - Type 2

def userDetails(**data):
    for i in data:
        print(i,":",data[i])

userDetails(Name="Mounika",Role="Trainer",Course="Python")










