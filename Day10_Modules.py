'''
import socket
host=socket.gethostname()
print(host)
import pywhatkit as p
a=input("Enter Data : ")
pywhatkit.search(a)
pywhatkit.sendwhatmsg_instantly("+919384542020", "Hello")
p.playonyt("Python Programming")
from queue import Queue
q = Queue(maxsize = 3)
print(q.qsize()) 
q.put('a')
q.put('b')
q.put('c')
print("\nFull: ", q.full()) 
print("\nElements dequeued from the queue")
print(q.get())
print(q.get())
print(q.get())
print("\nEmpty: ", q.empty())
q.put(1)
print("\nEmpty: ", q.empty()) 
print("Full: ", q.full())

import numpy as m
a=m.array([1,2,3,4,5,6])
print(a)
print(m.min(a))
print(m.shape(a))
print(m.max(a))
print(m.sqrt(a))
print(m.mean(a))
print(m.median(a))

import numpy as np
arr = np.array([1,2,3,4,5])
np.save('my_array.npy', arr)
loaded = np.load('my_array.npy')
print(loaded)

import matplotlib.pyplot as plt
import numpy as np
# Students' height and weight
height = np.array([150, 155, 160, 165, 170, 175, 180])
weight = np.array([45, 50, 55, 60, 65, 72, 78])
plt.scatter(height, weight, color='blue')
plt.title('Height vs Weight of Students')
plt.xlabel('Height (cm)')
plt.ylabel('Weight (kg)')
plt.show()
'''
import matplotlib.pyplot as plt
import numpy as np
# Temperature over a week
days = np.array(['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'])
temperature = np.array([30, 32, 31, 29, 35, 36, 34])
plt.plot(days, temperature, color='green', marker='o')
plt.title('Daily Temperature Over a Week')
plt.xlabel('Days')
plt.ylabel('Temperature (°C)')
plt.show()












