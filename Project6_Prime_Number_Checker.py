# Prime Number check
choice=input("DO you want to check the given Number is prime or not? (Y/N)").upper()
if choice=='Y':
    n=int(input("Enter the number: "))
    if n<=1:
        print("Not prime")
    else:
        for i in range(2,n):
            if n%i==0:
                print("Not prime")
            else:
                print("Prime")
elif choice=="N":
    print("Exiting")
else:
    print("Invalid choice!!")
