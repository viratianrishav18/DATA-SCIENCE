##########DICTIONARY##########
# # This is a dictionary named 'dic' with the following key-value pairs:
# # - type: 'dictionary'
# # - name: 'Rishav'
# # - age: 23
# # - city: 'Bangalore'
# # - country: 'India'
# dic={"type": "dictionary",    "name":"Rishav",    "age": 23,    "city": "Bangalore",    "country":"INDIA"}

# # Print the entire dictionary
# print(dic)

# # Print the value associated with the key 'name'
# print(dic["name"])

# # Try to print the value associated with the key 'name2' (which does not exist)
# print(dic["name2"])

# # Try to print the value associated with the key 'name2' (which does not exist) using the 'get' method
# print(dic.get("name2"))

# # Iterate through the keys of the dictionary and print them
# for key in dic.keys():
#    print(key)

# # Iterate through the values of the dictionary and print them
# for value in dic.values():
#    print(value)

# # Iterate through the items (key-value pairs) of the dictionary and print them
# print(dic.items())
# for key,value in dic.items():
#    print(key,value)

# ###################### Methods in dictionary ##################

# # This is another dictionary named 'ep' with the following key-value pairs:
# # - 122: 34
# # - 123: 434
# # - 324: 45
# # - 345: 56
# ep={122:34,123:434,324:45,345:56}

# # This is another dictionary named 'ep2' with the following key-value pairs:
# # - 222: 67
# # - 566: 78
# ep2={222:67,566:78}

# # Update the 'ep' dictionary with the key-value pairs of the 'ep2' dictionary
# ep.update(ep2)
# print(ep)

# # Clear all the key-value pairs from the 'ep' dictionary
# ep.clear()

# # Remove the key-value pair associated with the key 122 from the 'ep' dictionary
# ep.pop(122)
# print(ep)

# # This is an empty dictionary named 'empt'
# empt={}

# # Print the 'empt' dictionary
# print(empt)

# # Remove and print the last key-value pair from the 'ep' dictionary
# ep.popitem()
# print(ep)

# # Delete the 'ep' and 'empt' dictionaries
# del ep,empt

# # Print the 'ep' dictionary, which has been deleted
# print(ep)

################IF__Else condition

# a=int(input("Enter ur age: "))
# print("ur age is %d" % a)
# #conditional operators (<,>,>=,<=,==,!=)
# print(a>18)
# print(a>=18)
# print(a<=18)
# print(a<18)
# print(a==18)
# print(a!=18)
# if (a>=18):
#     print("you are eligible to vote")
# else:
#     print("you are not eligible to vote")

# print("end the statement")

# appleprice=10
# budget=200

# if (budget-appleprice>50):
#     print("Alexa,add 1 kg apple to the cart")
# elif (budget-appleprice>70):
#     print("Alexa,ok you can buy")
# else:
#     print("Alexa,do not add apples to the cart")

# num=int(input("enter the num: "))
# if num<0:
#     print("num is negative.")
# elif num==0:
#     print("num is zero.")
# elif num==999:
#     print("num is special.")
# else:
#     print("num is positive.")
# print("ok donr>>>...!!!")       

# num=int(input("enter the num: "))
# if num<0:
#     print("num is negative.")
# elif num>0:
#     if num<=10:
#         print("num is between 0 and 10.")
#     elif num>10 and num<=20:
#         print("num is btw 11-20")
#     else:
#         print("num is btw 20")
# else:
#     print("num is zero")
    
a=343
b=4544
print("A") if a>b else print("=") if a==b else print("B")

c=9 if a<b else 0
print(c)

