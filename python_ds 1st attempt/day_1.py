# a = 5735743573  # an integer variable 'a' is assigned the value 5735743573
# print(a)

# a1 = 438743  # an integer variable 'a1' is assigned the value 438743

# c = None  # a variable 'c' is assigned the value None
# d = True  # a boolean variable 'd' is assigned the value True
# b = "Rishav"  # a string variable 'b' is assigned the value "Rishav"
# e = 554.54  # a float variable 'e' is assigned the value 554.54
# f = complex(4, 5)  # a complex number variable 'f' is assigned the value (4+5j)
# print(b)  # print the value of variable 'b'
# print(a + a1)  # print the sum of variables 'a' and 'a1'
# print("the type of a is ", type(a))  # print the type of variable 'a'
# print("the type of a is ", type(b))  # print the type of variable 'b'
# print("the type of a is ", type(c))  # print the type of variable 'c'
# print("the type of a is ", type(d))  # print the type of variable 'd'
# print("the type of a is ", type(a1))  # print the type of variable 'a1'
# print("the type of a is ", type(e))  # print the type of variable 'e'
# print("the type of a is ", type(f))  # print the type of variable 'f'
# print(f)  # print the value of variable 'f'

# list1 = [5, 5.6, [3.4, 3763], ["apple", "banana"], "me"]  # a list containing various data types
# print(list1)  # print the list

# tuple1 = (5, 5.6, (3.4, 3763), ("apple", "banana"), "me")  # a tuple containing various data types
# print(tuple1)  # print the tuple

# dict1 = {"india": "delhi", "age": 177, "me": "you", "us": True}  # a dictionary with string keys and various value types

# print(dict1)  # print the dictionary

# name = "Rishav"  # a string variable 'name' is assigned the value "Rishav"
# friend = input("Enter your friend's name: ")  # take input from the user for their friend's name
# another_frnd = "vishal"  # a string variable 'another\_frnd' is assigned the value "vishal"
# str = 'hey i need an \'apple\''  # a string variable 'str' is assigned the value 'hey i need an \'apple\''
# print(friend)  # print the value entered by the user for their friend's name
# print(another_frnd)  # print the value of variable 'another\_frnd'
# print(str)  # print the value of variable 'str'

# print("hello, " + name)  # print "hello, " followed by the value of variable 'name'

# str2 = '''hii Rishav,
#         how are you?
#         hows the trip
#         hows the day'''  # a multiline string variable 'str2' is assigned a value
# print(str2)  # print the value of variable 'str2'

# print(str2.split())  # print the list obtained by splitting 'str2' on whitespace

# print(str2.splitlines())  # print the list obtained by splitting 'str2' on newline characters

# print(str2.strip())  # print the string obtained by removing leading and trailing whitespace from 'str2'

# print(name[0])  # print the first character of the value of variable 'name'
# print(name[1])  # print the second character of the value of variable 'name'
# print(name[2])  # print the third character of the value of variable 'name'
# print(name[3])  # print the fourth
# print(name[4])  # prints the 5th character of the 'name' string

# print("lets use a for loop")  # prints a message

# for char in name:  # starts a for loop that iterates over each character in the 'name' string
#     print(char)  # prints the current character
#     num = 98
#     print(num)  # prints the number 98

# name1 = "rishav,shubham"
# print(name1[0:8])  # prints the first 8 characters of the 'name1' string

# print(len(name1))  # prints the length of the 'name1' string

# fruit = "mango"
# len1 = len(fruit)
# print("MANGO IS a", len1, "letter word")  # prints a message with the length of the 'fruit' string

# print(fruit[0])  # prints the first character of the 'fruit' string
# print(fruit[-1])  # prints the last character of the 'fruit' string

# # slicing
# print(fruit[0:3])  # prints the first 3 characters of the 'fruit' string
# print(fruit[0:4])  # prints the first 4 characters of the 'fruit' string
# print(fruit[0:5])  # prints the first 5 characters of the 'fruit' string
# print(fruit[0:6])  # prints the first 6 characters of the 'fruit' string
# print(fruit[0:7])  # prints the first 7 characters of the 'fruit' string
# print(fruit[0:len(fruit) - 3])  # prints the first 3 characters of the 'fruit' string

# # or we can do like this also
# print(fruit[:3])  # prints the first 3 characters of the 'fruit' string
# print(fruit[:4])  # prints the first 4 characters of the 'fruit' string
# print(fruit[:5])  # prints the first 5 characters of the 'fruit' string
# print(fruit[:6])  # prints the first 6 characters of the 'fruit' string
# print(fruit[:7])  # prints the first 7 characters of the 'fruit' string
# print(fruit[:-3])  # prints the string till the second last character

# # strings are immutable
# a = "rishav"
# print(len(a))  # prints the length of the 'a' string
# print(a.upper())  # prints the 'a' string in uppercase
# print(a.lower())  # prints the 'a' string in lowercase
# print(a)  # prints the original 'a' string
# b = "rishav !!!!! !!#!!!!!!"
# print(b.rstrip("# !"))  # prints the 'b' string with all '!' characters removed from the end
# print(b.replace("shav", "hgvgvbghhj"))  # prints the 'b' string with the first occurrence of 'rishav' replaced by 'Ragini'
# print(b.split(" "))  # splits the 'b' string into a list of words and prints the list
# print(b.capitalize())  # prints the 'b' string with the first character capitalized

# str1 = "hlw guys ,welcome to my blog...."
# print(len(str1))  # prints the length of the 'str1' string
# print(len(str1.center(64)))  # prints the length of the 'str1' string centered in a 64-character wide string
# print(str1.center(64))  # prints the 'str1' string centered in a 64-character wide string
# print(str1.endswith("...."))  # prints True if the 'str1' string ends with '....', otherwise False
# print(str1.endswith("guys", 4, 8))  # prints True if the 'str1' string contains 'guys' between the 4th and 8th characters, otherwise False

# print(str1.find("guys"))  # prints the index of the first occurrence of 'guys' in the 'str1' string, or -1 if not found
# str2 = "Welcometomyhome"
# print(str2.isalnum())  # prints True
# str3="welcome33"
# print(str3.isalnum())   #if all characters in a string is alphanumeric or not then it return True otherwise False

# print(str3.isalpha())             # if all character in a string is alphabetical or not then it return True or False

# str4="hello World"
# print(str4.startswith('h'))
# print(str4.islower())   # it checks whether all characters in a string is lower or not
#                           # if yes then return True else

# print(str4.isprintable())      #if true then only printable
# str5="hey guys\n"
# print(str5.isprintable())

# str6="so guys we r on now"
# print(str6.isspace())
# space="        "
# print(space.isspace())

# str7="To Kill  A Mocking Bird"
# print(str7.istitle())

# print(str7.swapcase())
# print(str7.title())



# fruit = "mango"
# len1 = len(fruit)
# print("MANGO IS a", len1, "letter word")  # prints a message with the length of the 'fruit' string

# print(fruit[0])  # prints the first character of the 'fruit' string
# print(fruit[-1])  # prints the last character of the 'fruit' string

# # slicing
# print(fruit[0:3])  # prints the first 3 characters of the 'fruit' string
# print(fruit[0:4])  # prints the first 4 characters of the 'fruit' string
# print(fruit[0:5])  # prints the first 5 characters of the 'fruit' string
# print(fruit[0:6])  # prints the first 6 characters of the 'fruit' string
# print(fruit[0:7])  # prints the first 7 characters of the 'fruit' string
# print(fruit[0:len(fruit) - 3])  # prints the first 3 characters of the 'fruit' string

