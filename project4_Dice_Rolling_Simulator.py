# Dice Rolling Simulator
import random
choice=input("Do you want to Roll a dice (Y/N):").upper()
while choice=='Y':
    dice=random.randint(1,6)
    print(f"yOU HAVE GOT {dice} on Rolling the Dice")
    
    choice=input("Do you want to continue again (Y/N):").upper()
if choice=='N':
    print("Exit Game")
else:
    print("INVALID INPUT!!!")
    