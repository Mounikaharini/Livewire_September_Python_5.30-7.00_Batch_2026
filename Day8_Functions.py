
def hi():
    print("hi")
    hi()
hi()

def login():
    u=input("Enter Username : ")
    p=int(input("Enter Password : "))
    if u=="mounika" and p==1234:
        print("Login Successful")
    else:
        login()
login()

#lambda function

def add(a,b):
    return a+b
l = add(9,90)
print(l)

m = lambda a,b:a+b
print(m(90,90))


#map function and filter function
def nameValidation(name):
    name = name.lower()
    number = 0
    symbols = 0
    for i in name:
        if i>='0' and i<='9':
            number+=1
        elif (i!=' ') and not((i>='a' and i<='z')):
            symbols+=1
    if number==0 and symbols==0:
        return name
    #else:
        #return name
        
names = ["Aarav","user_123","Diya","Rohan","player#1","123_user","Vikram","Sneha"]
output=list(map(nameValidation,names))
print(output)

output=list(filter(nameValidation,names))
print(output)




















































