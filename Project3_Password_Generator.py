# Password Generator
import random
length=int(input("Enter the length of a password you want to create:"))
print("Do you want number? symbols? uppercase letters?")
use_uppercase = input("Do you want uppercase letters? (Y/N): ").upper()
use_numbers = input("Do you want numbers? (Y/N): ").upper()
use_symbols = input("Do you want symbols? (Y/N): ").upper()
lowercase = list('abcdefghijklmnopqrstuvwxyz')
uppercase = list('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
numbers = list('0123456789')
symbols = list('!@#$%^&*()_+')

password_pool=[]
password_pool = lowercase[:]
if use_uppercase=='Y':
    password_pool+=uppercase
if use_numbers=='Y':
    password_pool+=numbers
if use_symbols=='Y':
    password_pool+=symbols
password=""
for i in range(length):
    password+=random.choice(password_pool)
print(password)
