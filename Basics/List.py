# sequence data type: these dayatype store multiple values in one variable 
# list , tuple, set , dictionary

"""
List: It is a collection of data which is ordered , mutable(Changable) and allows duplicates values
Different type of data type stored
"""

# my_list = [10,20,50,70]
# print(type(my_list))

# fruits = ["apple","banana","mango","apple"]

# Index start with 0
my_list = [10,20,50,70]
print(my_list[0])  # -> first element
print(my_list[-1]) # -> last element

# Nested lost
"""    
         # 0        1
list = [['apple','banana'], # 0
        ['orange','kiwi'], # 1
        ['cat','dog'],] # 2
print(list[0][0])
print(list[1])
""" 
# looping through list 
# for i in fruits:
#     print(i)
# Methods of list
"""
append(element): add element at the last index of list
insert(index, element): add element at the given index
remove(value): removes given element from list
pop(index):remove element at given index
sort(): ascending or descending
reverse():reverse a list
len(): return length of list
clear(): removes all element from list
count(): returns count of occurange of an element in a list
index(): returns index of an element in a list
"""

# Practical
""" 
1. append
my_list = [10,20,50,70,80,90]
my_list.append(99)
print(my_list)
"""
""" 
2. insert
my_list = [10,20,50,70,80,90]
my_list.insert(5,26)
print(my_list)
"""
""" 
3. remove
my_list = [10,20,50,70,80,90,10,80,50]
my_list.remove(50)
print(my_list)
"""

""" 
4. pop
my_list = [10,20,50,70,80,90,10,80,50]
my_list.pop(3)
print(my_list)

"""
"""
5. reverse
my_list = [10,20,50,70,80,90,10,80,50]
my_list.reverse()
print(my_list)
"""
""" 
6. len
my_list = [10,20,50,70,80,90,10,80,50]
print(len(my_list))
"""
""" 
7. clear
my_list = [10,20,50,70,80,90,10,80,50]
my_list.clear()
print(my_list)
"""
""" 
8. count
my_list = [10,20,50,70,80,90,10,80,50]
print(my_list.count(50))
"""
""" 
9. index
my_list = [10,20,50,70,80,90,10,80,50]
print(my_list.index(50))
"""
""" 
10. sort in ascending order
my_list = [10,20,50,70,80,90,10,80,50]
my_list.sort()
print(my_list)

sort in descending order
my_list = [10,20,50,70,80,90,10,80,50]
my_list.sort(reverse = True)
print(my_list)

"""