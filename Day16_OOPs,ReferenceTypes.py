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
