# Number Guessing Game
import random
a=random.randint(1,100)
count=0
while True:
    try:
        b= int(input("Guess The Number from 1 to 100:"))
        if b<1 or b>100:
            print("Error!!!, Enter the number between 1 to 100")
            continue
        count+=1
        if b>a:
            print("PLEASE GUESS LOWER NUMBER")
        elif b<a:
            print("PLEASE GUESS HIGHER NUMBER ")
        else:
            print("Congratulations! You guessed the correct number!")
            print(f"You have Gussed in {count} attempts")
            break     
    except ValueError:
        print("Invalid! Enter valid Input")