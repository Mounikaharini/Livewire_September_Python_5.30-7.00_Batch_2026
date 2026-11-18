'''
import random as r
print(r.random())
print(r.randint(-10,-1))
print(r.randrange(1,10,3))
print(r.randrange(2301,9876,4))

import sys as s
a=dir(s)
#print(a)
#print(s.path)
print(s.version)

import webbrowser
webbrowser.open_new_tab("https://www.python.org/")

import calendar as c
print(c.month(2023,8))
print(c.isleap(2023))
print(c.calendar(2025))

import time
for i in range(5):
    time.sleep(1)
    print(i)
print(time.ctime())

import datetime as d
print(d.datetime.now())

import math
print(math.pi)#3.1415
print(math.ceil(5.6))#6
print(math.floor(5.6))#5
print(math.factorial(5))#120
print(math.sqrt(25))#5.0
'''

import turtle
star = turtle.Turtle()
star.right(75)
star.forward(100)
for i in range(4):
    star.right(144)
    star.forward(100)
turtle.done()








