class Validation1:
    def nameValidate(name):
        for i in name:
            if not((i>='a' and i<='z') or (i>='A' and i<='Z') or i==' '):
                return "Invalid Name"
        return "Valid Name"
    def pwdValidate(pwd):
        if len(pwd)>=8 and len(pwd)<=15:
            u , l , s , n = 0
            for i in pwd:
                if i.islower():
                    l+=1
                elif i.isupper():
                    u+=1
                elif n.isdigit():
                    n+=1
                elif not(i.isspace()):
                    s+=1
                else:
                    return "Inavalid Password"
            if u>=1 and l>=1 and s>=1 and n>=1:
                return "Valid Password"
            else:
                return "Inavlid password missing combination"
        else:
            return "Character length must be 8 to 15"

class Validation2(Validation1):
    def emailValidate(mail):
        if not(mail.endswith("@gmail.com")):
            return "Invalid Email"
        else:
            return "Valid Email"

class Validation3(Validation2):
    def phValidate(ph):
        if ph.startswith("+91"):
            if len(ph)==13:
                if ph[3]>=6 and ph[3]<=9:
                    return "Valid Phone Number"
                else:
                    return "Invalid Phone Number"
            else:
                return "Invalid Phone Number Length"
        else:
            return "Invalid Country Code"















        
