# # # List in Python
# # l = [3, 5, 6, "RIshav", True]
# # print(l)  # Output: [3, 5, 6, 'RIshav', True]
# # print(type(l))  # Output: <class 'list'>
# # print(l[0])  # Output: 3
# # print(l[1])  # Output: 5
# # print(l[-3])  # Output: 6

# # # Check if 7 is in the list
# # if 7 in l:
# #    print("yes")
# # else:
# #    print("no")  # Output: no

# # # Same operations can be performed on strings as they are also considered as lists of characters
# # print("Rishav"[0:4])  # Output: Rish

# # # List slicing
# # print(l[:4])  # Output: [3, 5, 6, 'RIshav']
# # print(l[1:])  # Output: ['RIshav', True]
# # print(l[:5:2])  # Output: [3, 'RIshav']

# # # List comprehension
# # lst = [i * i for i in range(5)]
# # print(lst)  # Output: [0, 1, 4, 9, 16]

# # # List sorting and appending
# # l2 = [1, 2, 3, 45, 56, 62]
# # l2.append(7)
# # print(l2)  # Output: [1, 2, 3, 45, 56, 62, 7]
# # l2.sort()
# # print(l2)  # Output: [1, 2, 3, 7, 45, 56, 62]
# # l2.sort(reverse=True)
# # print(l2)  # Output: [62, 56, 45, 7, 3, 2, 1]
# # l2.reverse()
# # print(l2)  # Output: [1, 2, 3, 7, 45, 56, 62]
# # print(l2.index(1))  # Output: 0
# # print(l2.count(7))  # Output: 1

# # # Copying and modifying lists
# # m = l2
# # m[0] = 0
# # print(l2)  # Output: [0, 2, 3, 7, 45, 56, 62]
# # m = l2.copy()
# # l2.insert(0, 343)
# # print(l2)  # Output: [343, 0, 2, 3, 7, 45, 56, 62]
# # print(m)  # Output: [0, 2, 3, 7, 45, 56, 62]

# # # Extending lists
# # l2.extend([45, 33, 53, 534, 534, 5, 3])
# # print(l2)  # Output: [343, 0, 2, 3, 7, 45, 56, 62, 45, 33, 53, 534, 534, 5, 3]

# # # Removing and popping elements
# # l2.remove(343)
# # print(l2)  # Output: [0, 2, 3, 7, 45, 56, 62, 45, 33, 53, 534, 534, 5, 3]
# # l2.pop(4)
# # print(l2)  # Output: [0, 2, 3, 7, 56, 62, 45, 33, 53, 534, 534, 5, 3]

# # # Clearing a list
# # l2.clear()
# # print(l2)  # Output: []

# #####TUPLES###############  

# tup=(1,)  # Defining a tuple with one element
# print(tup)

# tuple=(21,3,"blue")  # Defining a tuple with multiple elements
# print(tuple)
# print(type(tuple))  # Printing the type of the tuple
# print(type(tup))  # Printing the type of the tup tuple

# tup=(2,3,8)  # Defining a tuple with multiple elements
# print(type(tup))  # Printing the type of the tup tuple
# print(type(tuple),tup)  # Printing the type and value of the tuple

# print(tup[0])  # Accessing the first element of the tuple
# print(tup[1])  # Accessing the second element of the tuple
# print(tup[2])  # Accessing the third element of the tuple

# a=(34,34,5,35,3,53)  # Defining a tuple with multiple elements
# print(type(a))  # Printing the type of the a tuple

# if 3 in tuple:  # Checking if the value 3 is present in the tuple
#    print("yes 3 is in tuple")

# b=a[0:4]  # Slicing the tuple a from index 0 to 4
# print(b)  # Printing the sliced tuple

# countries=("spain","italy","england","germany")  # Defining a tuple with country names
# temp=list(countries)  # Converting the tuple to a list
# temp.append("Russia")  # Adding an element to the list
# temp.pop(3)  # Removing an element from the list based on index
# temp[2]="finland"  # Updating an element in the list
# countries=tuple(temp)  # Converting the list back to a tuple
# print(countries)  # Printing the final tuple

# a=("BHARAt","Pakistan","mayanmar","Afghanistan","BAngladesh","Srilanka")  # Defining a tuple with country names
# b=("china","Vietnam","Bhutan")  # Defining a tuple with country names
# southEastAsia=a+b  # Concatenating tuples a and b
# print(southEastAsia)  # Printing the concatenated tuple

# c=(3,23,23,32,23,23,23,23)  # Defining a tuple with integer values
# print(c.count(23))  # Counting the occurrences of 23 in the tuple
# print(c.index(23))  # Finding the index of the first occurrence of 23 in the tuple
# print(c.index(23,2,5))  # Finding the index of the first occurrence of 23 in the tuple within the specified range
# print(len(c))  # Finding the length of the tuple

# ############SETS#########################

# s={2,3,4,2,4,5,67,8,8,9}  # Defining a set with unique integer values
# print(s)  # Printing the set
# print(type(s))  # Printing the type of the set

# p={"carla",34,False,5.6,7.8}  # Defining a set with unique values of different types
# print(p)  # Printing the set

# m=set  # Creating an empty set using the set constructor
# print(type(m))  # Printing the type of the set

# n={}  # Creating an empty dictionary, not a set
# print(type(n))  # Printing the type of the n dictionary

# for value in s:  # Iterating through the elements of the set s
#   print(value)  # Printing each value

# s1={1,2,3,45,4}  # Defining a set with unique integer values
# s2={6,7,8,9}  # Defining a set with unique integer values
# print(s1.union(s2))  # Finding the union of sets s1 and s2
# print(s1,s2)  # Printing the sets s1 and s2

# s1.update(s2)  # Updating set s1 with the elements of set s2
# print(s1,s2)

# # Define two sets v and j containing city names
# v = {"TOKYO", "madrid", "berlin", "Delhi"}  # Set v
# j = {"TOKYO", "Delhi", "Seoul", "madrid"}  # Set j

# # Find the intersection of the two sets and print it
# cities = v.intersection(j)  # Intersection of v and j
# print(cities)  # Print the intersection

# # Update set v with the intersection of v and j
# v.intersection_update(j)  # Update set v with the intersection
# print(v)  # Print the updated set v

# # Find the symmetric difference of the two sets and print it
# i = v.symmetric_difference(j)  # Symmetric difference of v and j
# print(i)  # Print the symmetric difference

# # Find the difference between the two sets and print it
# f = v.difference(j)  # Difference between v and j
# print(f)  # Print the difference

# # Define two sets z and b containing integers and strings
# z = {2, 3, 4, 5, 6, 7, 89, 67, 8, 9, 9}  # Set z with integers
# b = {3, 4, 5, 6, 7, 89, 4}  # Set b with integers

# # Check if sets z and b are disjoint and print the result
# print(z.isdisjoint(b))  # Check if z and b are disjoint

# # Check if set z is a superset of set b and print the result
# print(z.issuperset(b))  # Check if z is a superset of b

# # Check if set b is a subset of set z and print the result
# print(b.issubset(z))  # Check if b is a subset of z

# # Add an element "RISHAV" to set z
# z.add("RISHAV")  # Add "RISHAV" to set z
# print(z)  # Print the updated set z

# # Remove the element 9 from set z
# z.remove(9)  # Remove 9 from set z
# print(z)  # Print the updated set z

# # Discard the element "R" from set z if it exists
# z.discard("R")  # Discard "R" from set z

# # Remove an arbitrary element from set z
# z.pop()  # Remove an arbitrary element from set z
# print(z)  # Print the updated set z

# # Delete set z
# del z  # Delete set z

# # Print the deleted set z (this will raise an error, as z no longer exists)
# print(z)  # This will raise an error