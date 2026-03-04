# password list check

password = "$pr1ng"

with open("season.txt","r") as file:
    for line in file:
        guess = line.strip()


        if guess == password:
            print("password faound:", guess)
            
        else:
            break