# python regex lib for pass strenght check
import re

password = input("Enter pass : ")

if (len(password)>=8 and
    re.search("[A-Z]",password) and
    re.search("[a-z]",password) and
    re.search("[0-9]",password) and
    re.search("[@!#$&*]",password)):
    print("STRONG")
else :
    print("WEAK")