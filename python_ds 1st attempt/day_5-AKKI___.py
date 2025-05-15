##############Functions

##############Functions

# Function to calculate the geometric mean of two numbers
def calculategmean(a, b):
    # Calculate the geometric mean
    mean = (a * b) / (a + b)
    # Print the geometric mean
    print(mean)

# Function to check if a number is greater than another number
def isgreater(a, b):
    # Check if a is greater than b
    if a > b:
        # Print the statement if true
        print("a is greater than b")
    else:
        # Print the statement if false
        print("b is greater than a")

# Function to check if a number is lesser than another number
def islesser(a, b):
    pass

# Initialize two variables
a = 9
b = 8

# Calculate the geometric mean and print it
calculategmean(a, b)

# Check if a is greater than b and print the result
isgreater(a, b)

# Initialize two more variables
c = 7
d = 6

# Calculate the geometric mean and print it
calculategmean(c, d)

# Check if c is greater than d and print the result
isgreater(c, d)

# Function to calculate the average of two numbers
def average(a, b):
    # Print the average of the two numbers
    print("The average is: ", (a + b) / 2)

# Calculate and print the average of 4 and 5
average(4, 5)

# Function to calculate the average of two numbers with default values
def average(a=9, b=2):
    # Print the average of the two numbers
    print("The average is: ", (a + b) / 2)

# Calculate and print the average without passing any arguments
average()

# Calculate and print the average with only passing one argument
average(5)

# Function to calculate the average of any number of arguments
def average(*numbers):
    # Print the type of the numbers variable
    print(type(numbers))
    # Print the numbers variable
    print(numbers)
    # Initialize the sum variable
    sum = 0
    # Loop through the numbers variable
    for i in numbers:
        # Add each number to the sum
        sum = sum + i
    # Print the average of the numbers
    print("Average is: ", sum / len(numbers))

# Calculate and print the average of multiple numbers
average(1, 2, 3, 4, 556, 6)

# Function to print the full name with middle name and last name
def name(fname, mname="jhon", lname="whatson"):
    # Print the full name
    print("HELLO", fname, mname, lname)

# Print the full name with only the first name
name("Amy")

# Print the full name with first name and middle name
name("Amy", "Agarwal")

# Print the full name with first name, middle name, and last name
name("AMy", "Agarwal", "jain")

# Function to calculate the average of any number of arguments
def average(*numbers):
    # Initialize the sum variable
    sum = 0
    # Loop through the numbers variable
    for i in numbers:
        # Add each number to the sum
        sum = sum + i
    # Calculate and return the average of the numbers
    return sum / len(numbers)

# Calculate the average of multiple numbers and print the result
c = average(1, 2, 3, 4, 556, 6)
print(c)

# Function to print the full name with any combination of first, middle, and last name
def name(**name):
    # Print the full name with any combination of first, middle, and last name
    print("Hello", name["first"], name["middle"], name["last"])

# Print the full name with only the first name
name(first="Abraham")

# Print the full name with first name and last name
name(first="Abraham", last="Devillers")

# Print the full name with all three names
name(first="Abraham", middle="Benjamin", last="Devillers")

def average(*numbers):
    print(type(numbers))
    print(numbers)
    sum=0
    for i in numbers:
        sum=sum+i
    return sum/len(numbers)

c=average(1,2,3,4,556,6)
print(c)



