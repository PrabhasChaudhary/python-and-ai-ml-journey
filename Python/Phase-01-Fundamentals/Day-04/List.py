# 1. Create a list of 10 numbers and print the first, last and middle element.
# 2. Create a list of 5 names and print it in reverse order using slicing.
# 3. Create a list of 10 numbers and print only the elements at even indices.

# l=[1,2,3,4,5,6,7,8,9,10]
# print(l[0])
# print(l[len(l)-1])
# print(l[((len(l)-1)//2)])

# *** reversing using slicling:
# l=["Ram","Shyam","Nam","Kam","Bam"]
# print(l[::-1])
# ***

# l= [1,2,3,4,5,6,7,8,9,10]
# print(l[::2])

# Method	                 Work
# append(x)       	Add x at end
# insert(i, x)	    Add x at index i
# extend(iterable)	Add multiple elements
# remove(x)	        Remove first matching x
# pop(i)	            Remove and return element at index i
# pop()	            Remove and return last element
# clear()         	Empty entire list


# Function / Operator	        Purpose
# len()	                Total elements
# in	                    Check if present
# not in	                Check if absent
# count()	                Count occurrences
# index()	                Find first occurrence index

# 1. Create a list of 10 numbers. Check whether 50 exists using in.
# 2. Create a list with duplicate values. Count how many times 10 occurs.
# 3. Create a list of five names. Search for a name and display its index if present; otherwise display "Not Found".

# l = ["Ram", "Shyam", "Bam", "Nam", "Kam"]
# name = input("Enter name to search: ").strip().title()
# if name in l:
#     print(f"Name found at index: {l.index(name)}")
# else:
#     print("Not Found")
