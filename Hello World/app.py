# import math

#Printing
"""
print("Mustafa Kamran")
print('M' * 10)
price = 10
is_published = False
print(price)
"""

#Excersice
"""
patientName = "John Smith"
age = 20
isNewPatient = True
"""

#Taking input
"""
name = input("What is your name? ")
print("Hi " + name)
"""

#Excersice
"""
personName = input("What is your name? ")
personColor = input("What is your favourite color? ")
print(personName + " likes " + personColor)
"""

#Type conversion
"""
birthYear = input("What is your birth year? ")
print(type)
#Whenever we take input, it will consider as string
age = 2025 - int(birthYear) # Here we are converting string into integer using type conversion
print(age)
"""

#Excersice
"""
userWeight = input("What is your weight? ")
convertedWeight = 0.453592 * int(userWeight)
print(convertedWeight)
"""

#String
"""
course = '''
Hi Smith,
I hope this mail finds you well.

Thanks
'''
#Here we can use both double quote(") and single quote(')
#This is used for multiline string
print(course)

courses = "Python for beginner"
print(courses[0])
print(courses[-1]) #It will give the character at the last index of the string
print(courses[-3]) #It will give the character at the third last index of the string
print(courses[0:3]) #It will give the string from 0 index to 2nd index (Not the 3rd index)
print(courses[3:]) #It will give the string from 3rd index to the last index
print(courses[:5]) #It will give the string from 0 index to the 4th index

another = courses[:] #Before colon 0 will be assumed and after colon the length of the string will be assumed
                     #So it will copy the string from "courses" variable to "another" variable
print(another)
"""

#Excersice
"""
name = "Mustafa"
print(name[1:-1]) #It will print the character from index 1 to 2nd last index of the string (Not the last index)
"""

#Formated String
"""
first = "Mustafa"
last = "Kamran"
color = "Black"
message = f'{first} [{last}] is a coder and he likes [{color}] colour' # For formatted string the syntax is f and any variables will be written inside curly brackets
print(message)
"""

#String methods
"""
course = "Python for Beginners"
print(len(course)) #It will give the length of the string
print(course.upper()) #It will convert the string to the uppercase
print(course.lower()) #It will convert the string to the lowercase
print(course) #The actual string is still the same, all the changes that have done will create a new string
print(course.find('o')) #It will give the index of the given character
print(course.find("Beginner")) #It will give the index from where the given string is started
print(course.replace("Beginners", "Absolute Beginners")) #It will replace the old string to the new string
print(course)
print(course.replace('P', 'J')) #It will replace the old character to the new character
print(course)
print("Python" in course) #It will check whether the given string is available in the variable or not 
"""

#Arithmetic operators
"""
print(10 / 3) #It will give the floating value
print((10 // 3)) #It will give the integer value
print(10 % 3) #It will give the remainder
print(10 ** 3) #It is exponent operator (10 to the power 3)
"""

#Operator precedence
"""
print(10 + 3 * 2) # Parenthesis > Exponential > Multiplication or Division > Addition or Subtraction
print(10 + 3 * 2 ** 2)
print((10 + 3) * 2 ** 2)
"""

#Maths function
"""
print(round(2.9)) #It will round off the number
print(abs(-8.8)) #It will convert the negative number to positive number
print(math.ceil(2.9)) #It will give the ceil value
print(math.floor(2.9)) #It will give the floor value
"""

#Conditional Statement
"""
is_hot = False
is_cold = False

if is_hot:
    print("It's a warm day")
    print("Drink plenty of waters")
elif is_cold:
    print("It's a cold day")
    print("Wear warm clothes")
else:
    print("It's a lovely day")
"""

#Excercise
"""
price = 1000000
has_good_credit = True

if has_good_credit:
    # print(0.1 * 1000000)
    down_payment = 0.1 * 1000000
else:
    # print(0.2 * 1000000)
    down_payment = 0.2 * 1000000

print(f"Down payment = ${down_payment}")
"""

#Logical Operator
"""
has_high_income = True
has_good_credit = True
has_criminal_record = True

if has_high_income and has_good_credit:
    print("Eligible for loan (AND operator)")

if has_high_income or has_good_credit:
    print("Eligible for loan (OR operator)")

if has_good_credit and not has_criminal_record:
    print("Eligible for loan (NOT operator)")
"""

#Comparison operator
"""
name = "Mustafa Kamran"

if len(name) < 3:
    print("Name must be at least 3 characters")
elif len(name) > 50:
    print("Name can be maximum of 50 characters")
else:
    print("Name looks good!")
"""

#Excercise
"""
weight = input("Weight: ")
unit = input("(L)bs or (K)g: ")

if unit == 'K' or unit == 'k':
    converted_weight = int(weight) * 2.204
    print(f"You are {converted_weight} pounds")
elif unit == 'L' or unit == 'l':
    converted_weight = int(weight) * 0.45
    print(f"You are {converted_weight} kilos")
"""

#While loop
"""
i = 1
while i <= 5:
    print(i)
    i = i + 1
print('Done')

k = 1
while k <= 10:
    print('*' * k)
    k = k + 1
print("Done")
"""

#Guess game
"""
secret_number = 9
guess_limit = 3
guess_count = 1

while guess_count <= guess_limit:
    number = input("Guess: ")
    if int(number) == secret_number:
        print("You won")
        break
    guess_count += 1
else: #While does also come with else part, and it will execute when the loop is not break using break statement or all the iteration of while loop is completed
    print("You failed")
"""

#Car game
"""
started = False
cmd = ""
while True:
    cmd = input(">").lower()
    if cmd == "start":
        if started:
            print("Car already started!")
        else:
            print("Car started")
            started = True
    elif cmd == "stop":
        if not started:
            print("Car already stopped!")
        else:
            print("Car stopped")
            started = False
    elif cmd == "help":
        print('''
start - to start the car
stop - to stop the car
quit - to quit
        ''')
    elif cmd == "quit":
        break
    else:
        print("Sorry, I don't understand!")
"""

#For loop
'''
#For loop is used to iterate within the collection of string, list, range function or any kind of object that have multiple items 
for item in "Python":
    print(item)

print(" ")

for item in ["Mustafa", "Kamran", "Computer"]:
    print(item)

print(" ")

for item in range(10):   #range is a built-in function which creates an object and throws a number during each iteration
    print(item)

print(" ")

for item in range(5, 10):  #Here it gives number from 5 to 9 (excluding 10)
    print(item)

print(" ")

for item in range(5, 10, 2):  #It gives the number from 5 to 9 with the gap of 2
    print(item)
'''

#Excercise
"""
prices = [10, 20, 30]
total = 0

for each_item in prices:
    total += each_item

print(f"Total: {total}")
"""

#Nested Loops
"""
for x in range(4):
    for y in range(3):
        print(f"({x}, {y})")
"""

#Excercise
"""
numbers = [2, 2, 2, 2, 8]

for i in numbers:
    output = ""
    for j in range(i):
        output += 'x'
    print(output)
"""

#List
"""
names = ['Mustafa', 'Kamran', 'Shahnawaz', 'Farhan', 'Saiyad']
print(names[1:4])  #It will print the string from 0 index to 3 index
print(names[2:])  #It will print the strings from 2 index to last index
print(names[:3])  #It will print the string from 0 index to 2 index
"""

#Excercise
"""
numbers = [10, 30, 25, 66, 9]
max_number = numbers[0]

for i in numbers:
    if i > max_number:
        max_number = i

print(max_number)
"""

#2D list
"""
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print(matrix)
matrix[0][2] = 30
print(matrix[0][2])

for row in matrix:
    for item in row:
        print(item)
"""

#list methods





























