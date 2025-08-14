import random

#using randome module to generate random output from computer
computer = random.choice([-1,0,1])

yourchoice = input("Enter Your Choise : ")
youdict = {"s":1 , "w":-1,"g":0}        
reversedict = {1:"Snake",-1:"Water",0:"Gun"}

you = youdict[yourchoice]

print(f"You Selected : {reversedict[you]}\nComputer Selected : {reversedict[computer]}")

if(computer == you):
    print("it's Draw")
else:
    if(computer == -1 and you == 1):  
        print("You Win!")
    elif(computer == -1 and you == 0):
        print("You Lose!")
    elif(computer == 1 and you == -1):
        print("You Lose!")
    elif(computer == 1 and you == 0):
        print("You Win!")
    elif(computer == 0 and you == -1):
        print("You Win!")
    elif(computer == 0 and you == 1):
        print("You Lose!")
    else:
        print("Somthing Went Wrong !")  