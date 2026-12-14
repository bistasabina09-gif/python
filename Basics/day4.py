# loop
"""
Syntax

for variable in sequence:
    statement
"""

# start - 1 inclusive
# stop -11 here 11 is exclusive
# step - jump

# for i in range(1,11,2):
#     print(i, end=',')

# for i in range(5):
#     print("Hello world",end=', ')

# for loop in string
""" 
str = "python"
for character in str:
    print(character)
"""

# Question1: wap to check whether a number is prime or composite
"""
num = int(input("Enter a number: "))
factor = 0
for i in range(1,num+1):
    if num % i == 0:
        factor+=1
if factor==2:
    print(f"{num} is prime")
else:
    print(f"{num} is composite")
 """

# while loop
""" 
syntax

while condition:
    statement
    control varialbe
"""
# i = 1
# while i<=5:
#     print(i)
#     i+=1

# Question 2: use while loop to display even number from 2-20
""" 
i = 2
while i<=20:
    print(i)
    i+=1
"""

# Question 3: Sum of natural numbers 
num = int(input("Enter a number: "))
i = 1
sum = 0
while i<=num:
    sum+=i
    i+=1
print(f"Sum of natural number {num} is sum {sum}")

