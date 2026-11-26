'''
f = open("file1.txt","r")
print(f.read())
print(f.read(2))
print(f.readline())
print(f.readlines())

f = open("file1.txt","w")
f.write("Hello1")
f.close()

f = open("file1.txt","a")
f.write()
f.close()

import os
#os.remove("file1.txt")
print(os.listdir())
'''

a = 10
#print(b)
#print(10/0)
#print(a[0])

b = {1:"hi"}
#print(b[2])


print("start")
try:
    c = int(input("Enter a data"))
    print(c)
except NameError as n:
    print(n)
except ValueError as n:
    print(n)
except Exception as e:
    print(e)
finally:
    print("I'm Finally")
print("end")

a=200
assert a==20,"I'm Error"
print("hi")

c = 900
if c!=90:
    raise ValueError("I'm Error")
else:
    print(c)

    

