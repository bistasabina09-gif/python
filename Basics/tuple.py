# tuple : A tuple is a collection of multiple values stored in a single variable.
# Type check
# t = (10,20,50,60)
# print(type(t))

# Tuple allows different data types.
# t = (1,"Hello", 30.124)

# tuple with single element
""" 
t = ("hello")
print(type(t))
"""
# t = ("hello",) # comma makes it tuple
# print(type(t))

# indexing
""" 
t= (19,20,50,80,100)
print(t[0])
print(t[-1])
print(t[3])
"""

# Tuple is immutable 
# immutable: Immutable means we cannot change, add, or remove elements after creating a tuple.
""" 
t = (10,50,8,70,90,30,80,70,40)
print(t[5])
t[5] = 60
print(t[5])
"""

# operation in tuple
""" 
t1 = (1,3,5)
t2 = (6,7,8)
print(t1+t2)
"""
# membership 
""" 
t = (10,50,8,70,90,30,80,70,40)
print(20 in t)
print(50 in t)
"""
# Unpacking => assign elements to individual variable
""" 
t = (100,200,300,400)
a,b,c,d = t
print(a)
print(b)
print(c)
print(d)
"""
# Type casting : Conversion
# list to tuple and vise versa
""" 
lst = [1,2,34,5]
t= tuple(lst)
print(t)

# Tuple to list
t = (10,50,80,90)
lst = list(t)
print(lst)
"""

# looping throught tuple 
colors = ("red","blue","navy","teal","yellow","emeraid")
for color in colors:
    print(color)