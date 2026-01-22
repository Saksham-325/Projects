# Simple calculator (CLI)
print("Hello! I am a Calculator")
print("Press 1 for addition")
print("Press 2 for subtraction")
print("Press 3 for Multiplication")
print("Press 4 for Division")
print("Press 5 for Modulus")
print("Press 6 for Square")
print("Press 7 for Cube")
print("Press 8 for Exit")
choice=int(input("Enter your choice:"))
if choice in[1,2,3,4,5]:
    num1=int(input("Enter the first number:"))
    num2= int(input("Enter the another number:"))
    if choice==1:
        result=num1+num2
        print("The result is:",result)
    elif choice==2:
        result=num1-num2
        print("The result is:",result)
    elif choice==3:
        result=num1*num2
        print("The result is:",result)
    elif choice==4:
        if num2==0:
            print("Invalid Input !!!")
        else:    
            result=num1/num2
            print("The result is:",result)
    elif choice==5:
        result=num1%num2
        print("The result is:",result)
elif choice in[6,7]:
    num3=int(input("Enter any number:"))
    if choice==6:
        result=num3*num3
        print("The result is:",result)
    elif choice==7:
        result=num3*num3*num3
        print("The result is:",result)
elif choice==8:
    print("Exiting Calculator")
else:
    print("Invalid choice !!!")



