# Fibonacci Series
choice=input("Do you want to generate fibonacci series (Y/N):").upper()
if choice=='Y':
    n=int(input("Enter a Number: "))
    first=0
    second=1
    for i in range(n):
        print(first,end=" ")
        next_num=first+second
        first=second
        second=next_num
        
        



