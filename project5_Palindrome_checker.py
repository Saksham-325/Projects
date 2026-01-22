# Palindrome check
choice=input("Do you want to check Palindrome (Y/N):").upper()
if choice=='Y':
    a=input("Enter a number or a string: ").lower()
    rev=a[::-1]
    if rev==a:
        print("The given number or a string is Palindrome")
    else:
        print("The given number or string is not palindrome")
elif choice=='N':
    print("Exit Testing")
else:
    print("Invalid Choice !!! ")  