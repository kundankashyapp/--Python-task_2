'''
Write a program that :
uses a for loop to iterate over number from 1 to 50.
calculate the sum of all integer in this range.
Display the sum.
'''


total = 0  

for num in range(1, 51):
    total += num  
    
print("The sum of numbers from 1 to 50 is:", total)