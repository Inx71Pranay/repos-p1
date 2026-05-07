import random 

choices = ["rock" ,"paper" , "scissor" ]

computer = random.choice(choices)
 
user = input('enter : ').lower()

print("computers choice : ", computer)

if user == computer:
    print( "its tie")
elif (user == "rock" and computer == "scissor") or\
     (user == "scissor" and computer == "paper") or\
     (user == "paper" and computer == "rock"):
    print("yoooo")
else:
    print("come letter")
