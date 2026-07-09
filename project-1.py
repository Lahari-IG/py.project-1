import re
import random
import string

def check(password):
    total=0

    if len(password)>=8:
        total+=1

    if re.search("[a-z]",password):
        total+=1

    if re.search("[A-Z]",password):
        total+=1

    if re.search("[0-9]",password):
        total+=1

    if re.search("[@#$%^&*]",password):
        total+=1

    if total<=2:
        print("Password Strength:Weak X")

    elif total<=4:
        print("Password Strength:Medium 👍")


    else:
        print("Password Strength:Strong 🔐")


def generate(length):
    chars=string.ascii_letters+string.digits+"@#$%^&*"
    password=''.join(random.choice(chars) for i in range(length))
    print("Generate Password:",password)



while True:
    print("\n---PASSWORD SECURITY ANALYZER AND GENERATOR---")
    print("1.Check Password")
    print("2.Generate Password")
    print("3.Exit")

    choice=input("Enter choice:")


    if choice =="1":
        p=input("Enter Password:")
        check(p)

    elif choice=="2":
        l=int(input("Enter Password Length"))
        generate(l)


    elif choice=="3":
             print("Program Ended")
             exit()
             break


    else:
        print("Invalid Choice")
        
