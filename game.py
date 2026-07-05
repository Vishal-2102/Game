import random

choices=["rock","paper","secisor"]

user=input("Enter ur choice= ").lower()

computer =random.choice(choices)

print("computer choose= ",computer)

if user == computer:
    print("it's a tie!!")

elif user == "rock" and computer == "secisor":
    print("you win!!")

elif user == "paper" and computer == "rock":
    print("you win!!")

elif user == "secisor" and computer == "paper":
    print("you win!!")

elif user in choices:
    print("computer win ")

else:
    print("invalid option")
    



