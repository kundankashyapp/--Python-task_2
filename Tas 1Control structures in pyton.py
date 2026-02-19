'''
write a python program that:
Takes an integer input from the user
checks wheather the number is even or odd using an if-else statement
Display the result accordingly
'''

num = int(input("enter a number: "))

if num % 2 == 0:
    print(f"{num} is an odd number.")
else:
    print(f"{num} is even number.")
