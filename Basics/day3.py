# f-string formatting
""" 
name = input("Enter a name: ")
age = int(input("Enter a age: "))
print(f"I am {name}, and i am {age} years old")
"""

# Condtional Statement: if , elif, else

"""
if syntax:

if condtion:
    statement
"""
""" 
age = int(input("Enter a age: "))
if age>=18:
    print("You can vote")
else: 
    print("You canot vote")
"""

# Difference between if and elif 
# if check only one condtion where as elif check the multiple condtion

# elif 
"""
elif syntax:
if condtion1:
    statement1
elif condition2:
    statement2
elif condition3:
    statement3
.
.

else:
    statement

"""

# input marks and display grades
""" 
marks = int(input("Enter a marks: "))
if marks>=90 and marks<=100:
    print("Grade A+")
elif marks>=80 and marks<=89:
    print("Grade A")
elif marks>=70 and marks<=79:
    print("Grade B+")
elif marks>=60 and marks<=69:
    print("Grade B")
else:
    print("fail")
"""

# Question 1: wap to check if a number is greater than 10
""" 
number = int(input("Enter a number: "))
if number> 10:
    print("Number is greater")
else:
    print("Number is not greater")
"""

# Question 2: wap to check if a number is 0, positive or negative
""" 
number = int(input("Enter a number: "))
if number == 0:
    print("Zero")
elif number < 0:
    print("Number is negative")
elif number > 0:
    print("Number is postive")
else:
    print("Invalid number")
"""
# Question 3: Enter a traffic light color and display appropriate message: Red-> stop
""" 
traffic_color = input("Enter a color: ").lower()
if traffic_color == "yellow":
    print("Slow")
elif traffic_color == "green":
    print("Walk")
elif traffic_color == "red":
    print("Stop")
else:
    print("Invalid color")
"""

# Comparision operator: ==,<=,>=,!=,<,>
# Logical operator: and,or,not
# and => Both True
# or => at least one true
# not => negation

# Question 4: Only Citizen and above 18 can vote
""" 
age = int(input("Enter a age: "))
is_citizen = True
if age>=18 and is_citizen == True:
    print("You can vote")
else:
    print("canot vote")
"""

# Question 5: if age is below 18 or a person is a student, the discount shall be given

age = int(input("Enter a age: "))
is_student = True
if age <=18 or is_student == True:
    print("you got discount")
else:
    print("You are not eligible for discount")