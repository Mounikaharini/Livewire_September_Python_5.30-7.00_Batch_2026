'''
class greet:
    def __init__(self):
        print("Welcome to python")
obj1 = greet()

class calculation:
    def __init__(self,m,n):
        self.a=m
        self.b=n
    def add(self):
        return self.a + self.b
obj = calculation(13,85)
print(obj.add())


#Calling One Constructor to another constructor

#Calling one constructor from another is known as constructor chaining. 

class parent:
    def __init__(self,a):
        print("Welcome to parent class")

class child(parent):
    def __init__(self,b,a):
        super().__init__(a)
        print("Welcome to child class")

#obj2 = parent()
obj3 = child(12,45)

'''

'''
"""this is a python class code"""
print(__doc__)

def fun1():
    """This is a function 1"""
    pass
print(fun1.__doc__)
'''

'''
#iterator
l = [1,2,3,3]
a = iter(l)
print(type(l))
print(type(a))
print(a)
print(next(a))
print(next(a))
print(next(a))
print(next(a))
#print(next(a))

#generator
def fun():
    for i in range(1,11,1):
        yield i
        #return i
print(list(fun()))

#closure
def fun1():
    def fun2():
        return "hello from fun 2"
    return fun2
va1 = fun1() #va1 = fun2() -> va1()
print(va1())

#decorator

def fun1(fun2):
    print("hello")
    return fun2

@fun1
def funx():
    print("hi")
funx()
'''

import tkinter as tk
from tkinter import *
from tkinter import messagebox

a = tk.Tk()
a.title("Login page")
a.geometry("1600x900")
a.config(bg="black")

title = Label(a,text="Welcome to the Login Page",bg="black",fg="white",font=("Consolas",26))
title.pack()

un = Label(a,text="Username",bg="black",fg="white",font=("Consolas",15))
un.place(x=450,y=150)
une = Entry(a,bg="black",fg="white",font=("Consolas",15),width=50)
une.place(x=450,y=200)

pw = Label(a,text="Password",bg="black",fg="white",font=("Consolas",15))
pw.place(x=450,y=250)
pwe = Entry(a,bg="black",fg="white",font=("Consolas",15),width=50,show="*")
pwe.place(x=450,y=300)

def submit():
    messagebox.showerror("Login","Someone is logged In here")
submit = Button(a,text="Submit login",bg="black",fg="white",font=("Consolas",15),command=submit)
submit.place(x=450,y=350)


a.mainloop()




        
