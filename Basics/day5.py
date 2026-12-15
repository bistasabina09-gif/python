# Control flow statement
# break
# pass
# continue
""" 
Break: The break statement is used to terminate a loop immediately when a certain condition is met.
"""
# Question 1: To terminate loop if i==5
# for i in range(1,10):
#     if i == 5:
#         break
#     print(i)

# 
# correct_pin = 123

# for attempt in range(3):
#     pin = int(input("Enter a pin: "))

#     if pin == correct_pin:
#         print("Pin is correct")
#         break
#     else:
#         print("Pin incorrect")

""" 
Continue: skips the current iteration and move to next i
loop doesn't stop, only current value is ignored
"""
# for i in range(1,10):
#     if i == 3:
#         continue
#     print(i,end= " ")

""" 
marks = [10,31,50,70,80,31,20,50,70]
for mark in marks:
    if mark < 32:
        continue
    print(f"calculating percentage for {mark}")

"""

"""
pass is a null statement. It does nothing when executed. It is used as a placeholder when you want to write code later.
"""

for i in range(1,10):
    pass