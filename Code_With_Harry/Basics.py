"""
print("Hello World", 7)

print('''
Hey I am a good boy 
and this viewer is also a good boy
''')  #This is called multiline printing

print('"Hey I am a good boy" \nand this viewer is also a good boy')  #Here \n is an escape sequence

print("Hey", 6, 7, sep="~", end="009")  #sep is a seperator used to separate string using given character and
                                        #end defines what to print at the end of the string
"""
from asyncio import new_event_loop

from numpy.ma.extras import average
from pytz import country_timezones

from Kamran import welcome

"""
a = 10
b = "Mustafa"
c = True
d = None
print("\nThe type of a", type(a))
print("The type of b", type(b))
print("The type of c", type(c))
print("The type of d", type(d))

#Data types: int, float, boolean, String, list, tuple(it is immutable), Mapped data(dictionary)
dict1 = {"name":"Sakshi", "age":20, "canVote":True}
print(dict1)
"""

#Everything is object in python

#Operators
"""
print(15//2) #It will give the integer part of the quotient
print(2**3)  #It will give the exponential value of 2 to the power 3
"""

#Excercise
"""
num1 = 20
num2 = 10

print("The sum of both number is:", num1+num2)
print("The subtraction of both number is:", num1-num2)
print("The multiplication of both number is:", num1*num2)
print("The division of both number is:", num1/num2)
"""

#Explicit typecasting
"""
string = "21"
number = 9
string_number = int(string)
print(string_number + number)
"""

#Implicit typecasting
"""
num1 = 10
num2 = 2.5
print(num1 + num2)  #It automatically converts int data type to float data type to avoid data loss
"""

#Taking user input
"""
num1 = int(input("Enter a number:"))   #It automatically takes input as a string
num2 = int(input("Enter second number:"))
print(num1 - num2)
"""

#String
"""
name = "Kamran"
apple = '''
Hi Kamran
How are you
"I want to eat an apple"
'''

print(name)
print(apple)
# print(name[0])
# print(name[1])

for char in apple:
    print(char)
"""

#String slicing
"""
fruit = "Mango"
name = "Harry"

print(len(fruit))
print(fruit[0:4]) #It will print the character from 0 index to 3 index
print(fruit[1:4]) #It will print the character from 1 index to 3 index
print(fruit[:5]) #It will print character from 0 index to 4 index
print(fruit[0:-3]) #It will print character from 0 index to len(fruit)-3 index i.e; 0 to 2 excluding 2
print(fruit[0:len(fruit) -3]) #This and above statements are same
print(fruit[-1:len(fruit) -3]) #Here index will be 4 to 2, so it will give error
print(fruit[-3:-1]) #Here index will be 2 to 4, so it will give character from 2 index to 3 index

print(name[-4:-2]) #Here index will be 1 to 3, so it will give the character from 1 index to 2 index
"""

#String method
"""
#Strings are immutable
a = "!!!Harry!!!!!!!!!!! Harry"
print(len(a)) #It will print the length of the string
print(a.upper()) #It will convert the string to the uppercase
print(a.lower()) #It will convert the string to the lowercase
print(a.rstrip("!")) #It will remove the given character from the string but only those characters which are after the string
print(a.replace("Harry", "John")) #It will replace every occurrence of old string to the given string
print(a.split(" ")) #It will split the given string with the help of given character and convert it into a list

blogHeading = "introduction to jS"
print(blogHeading.capitalize()) #It will convert the first character of the string to uppercase and others to lowercase

str1 = "Welcome to the console!!!"
print(len(str1)) #It will shift the given string to the center by given no. of spaces
print(len(str1.center(50)))

print(a.count("Harry")) #It will count the no. of occurrence of the given characters in the string

print(str1.endswith("!!!")) #It will check whether the string ends with the given character or not

print(str1.endswith("to", 4,10)) #It will check whether the string ends with the given character within the given range

str2 = "He's name is Dan. He is an honest man"
print(str2.find("is")) #It will give the index of the first occurrence of the given character, and return -1 if it's not present
# print(str2.index("ish")) #It is similar to the find method, but the difference is it will give error if the character is absent

str3 = "WelcomeToTheConsole"
print(str3.isalnum()) #It will check whether the string is consist of A-Z or a-z or 0-9, if any other character or punctuations are present then it will return false including space

str4 = "Welcome"
print(str4.isalpha()) #It will check whether the given string is consist of A-Z or a-z, if any other character or punctuations or 0-9 are present then it will return false including space
print(str4.islower()) #It will return True if all the characters are in lowercase

str5 = "We wish you a good life\n"
print(str5.isprintable()) #It will return True if all the characters are printable in the string, Here it will return false because \n is not printable

str6 = "       "
print(str6.isspace()) #It will check whether the given string contains only spaces or not

str7 = "World Health organization"
print(str7.istitle()) #It will return True if first letter of each word is capitalized
print(str7.startswith("World")) #It will check whether the string starts with the given characters or not
print(str7.swapcase()) #It will convert lowercase to uppercase and uppercase to lowercase
print(str7.title()) #It will capitalize each word of the string
"""


#Conditional Statement
"""
applePrice = 200
budget = 250

if applePrice <= budget:
    print("Add 1kg apple to the cart")
else:
    print("Do not add apple to the carts")
"""

#Excercise
"""
import time

current_time = int(time.strftime('%H'))

if current_time >= 5 or current_time < 12:
    print("Good Morning")
elif current_time >= 12 or current_time < 21:
    print("Good Evening")
else:
    print("Good Night")
"""

#Match case statement (Just like switch case)
"""
x = int(input("Enter a number: "))

match x:
    case 1:
        print("It's a Monday")
    case 2:
        print("It's a Tuesday")
    case 3:
        print("It's a Wednesday")
    case 4:
        print("It's a Thursday")
    case 5:
        print("It's a Friday")
    case 6:
        print("It's a Saturday")
    case 7:
        print("It's a Sunday")
    case _ if x == 8:           #We can have multiple default cases
        print("You entered one extra number")
    case _ if x == 9:
        print("You entered two extra number")
    case _:
        print("Invalid input")
"""

#For loop
"""
name = "Kamran"

for alphabet in name:
    print(alphabet)

colors = ["Red","Black", "Green", "Blue", "Yellow"]

for items in colors:
    if items == "Black":
        print(items, " : Favourite colour")
    else:
        print(items)
    for each_item in items:
        print(each_item)

for i in range(5):  #This loop will print from 0 to 4
    print(i)

for i in range(1, 6):  #This loop will print from 1 to 5
    print(i)

for i in range(1, 17, 3):   #This loop will print from 1 to 16 with the gap of 3
    print(i)
"""

#While loop
"""
i = int(input("Enter a number: "))
while i <= 38:
    i = int(input("Enter a number: "))
else:           #This will execute when the while condition become false
    print("I am inside else")
"""

#break and continue statement
"""
for i in range(1, 13):
    if i == 5:
        continue
    print('5 X', i, '= ', 5*i)

print("")

for i in range(1, 13):
    if i == 11:
        break
    print('5 X', i, '= ', 5*i)
"""

#Functions
"""
def mean(a, b):
    print((a*b)/(a+b))

def isGreater(a, b):
    if a > b:
        print("First number is greater")
    elif b > a:
        print("Second number is greater")
    else:
        print("Both numbers are equal")

a = 10
b = 20
mean(a, b)
isGreater(a, b)

c = 30
d = 30
mean(c, d)
isGreater(c, d)
"""

#Function argument
#Default argument ->
"""
#In this argument, if we do not provide any argument during calling the function then it takes default value as it is given 1 and 2
def avg(a = 1, b = 2):
    print("Average of given numbers is:", (a+b)/2)

avg()
avg(5, 3)  #Here we give the value to the arguments then it overwrite the value given as a default
avg(3)   #Here we give only value of a and the value of b value will be the default value given in the method 
avg(b = 8)  #Here we give the value of b only

print("")

def name(fname = "Mustafa", mname = "Kamran", lname = "Ashraf"):
    print("Name:", fname, mname, lname)

name()
name(fname="Mohammad", lname="Khan")
"""
#Keyword argument ->
"""
#In this argument we provide the value by specifying the name of variable, so that we do not need to take care of order of variable
def name(fname, mname, lname):
    print("Name:", fname, mname, lname)

name(mname="Kamran", lname="Ashraf", fname="Mustafa")
"""
#Required argument ->
"""
#In this argument we need to provide the value, otherwise it will give error
def avg(a, b, c):
    print("Average: ", (a+b+c)/2)

avg(5, 6, 8)
#avg(5, 6)  #It will give error, because the number of arguments is not completed
"""
#Arbitary arguments ->
"""
#In this argument, the numbers are stored in the form of tuples, so we can give multiple number at the time of method calling
def avg(*numbers):
    print(type(numbers))
    total = 0
    for i in numbers:
        total += i
    print("Average of given numbers:", total/len(numbers))

avg(5,6)
avg(5,7,8,9,3,4)
"""

#return statement
"""
def avg(*marks):
    total = 0
    for i in marks:
        total += i
    return total/len(marks)  #It will return the value and control both to the method calling statement

average_marks = avg(88, 80, 77, 92, 73)  
print("Average marks of student:", average_marks)
"""

#list
"""
#They are ordered collection of data items
#It is mutable i.e, it can be change and altered
#It is enclosed with square bracket
marks = [3, 5, 6, "Kamran", True, 6, 7, 2, 32, 325, 23]
print(marks)  #It will print the whole list
#It will print the item present at the given index
print(marks[0])
print(marks[3])
print(marks[6])
#Negative index
print(marks[-3])  #It will print the 3rd item from the last of the list, or we can say len(marks)-3, this will be the exact index
#To check whether the particular item present in the list or not
if 7 in marks:
    print("Present")
else:
    print("Absent")

#Same thing applies for string as well
if "ran" in "Mustafa":
    print("It is present")
else:
    print("It's not present")

#Jumping index
print(marks[:])  #It will print the whole list, here it is assumed as marks[0:len(marks)]
print(marks[1:9])  #It will print the list from index 1 to index 8
print(marks[1:9:3])  #It will print the list from index 1 to index 8 with the gap of 3. Output:[index 1, index4, index7]

#list comprehension
#It is used to create list with the help of other iterables(list, tuples, dictionary etc.)
lst = [i for i in range(10)]  #It will create a list from 0 to 9
print(lst)

lst = [i*i for i in range(8)]
print(lst)

lst = [i for i in range(1,10) if i%2 == 0]  #It will create a list of even numbers from 1 to 9
print(lst)

color = ["Red", "Pink", "Orange", "Blue", "Black", "Green", "Burgundy"]
color_with_b = [i for i in color if "B" in i]
print(color_with_b)
color_with_lengths = [i for i in color if len(i) > 4]
print(color_with_lengths)
"""

#list methods
"""
lst = [11, 45, 1, 2, 4, 6, 1, 1]
lst1 = ["violet", "indigo", "blue", "green"]
lst2 = ["red", "orange", "purple", "white"]
print(lst)  #It will print the whole list
lst.append(7)  #It will add 7 to the last in the list
print(lst)
lst.sort()  #It will sort the list in ascending order
print(lst)
lst1.sort()
print(lst1)
lst.sort(reverse=True)  #It will sort the list in descending order, The default parameter of reverse is False
print(lst)
lst.reverse()  #It will reverse the list
print(lst)
print(lst.index(1))  #It will give the index of the first occurrence of the given item
print(lst1.index("green"))  #Same as above
print(lst.count(1))  #It will give the number of occurrence of the given item
new_lst1 = lst1.copy()  #It will create a copy of given list, so any operations perform on the new list does not change the original list
print(lst1)
print(new_lst1)
new_lst1[2] = "black"
print(new_lst1)
lst.insert(7,900)  #It will insert the given item at the given index number, here it will insert 900 at index 7
print(lst)
lst1.insert(2,"black")  #Same as above
print(lst1)
lst1.extend(lst2)  #It will add all item of one list to another list
print(lst1)
print(lst2)
new_list = lst1 + lst2  #It will concatenate one list with other and create a new list
print(new_list)
print(lst1)
print(lst2)
"""

#Tuples
"""
#These are ordered collection of data items
#They are enclosed with round brackets
#All the operations are same in tuples as list, except tuples cannot be altered
tup = (1, 2, 76, 342, 32, "green", True)
tup1 = (1,)
print(type(tup), tup)
print(type(tup1), tup) #It will print that the type of tup1 is integer if the comma is not give their
print(tup[1:6]) #It just prints the items from 1 index to 5 index, but the actual tuple is still the same
"""

#Manipulating tuples
"""
#Tuple are immutable, in order to manipulate it, we need to convert tuple into list and after manipulating list, we again convert list into tuple
tup = ("Spain", "Italy", "India", "England", "Germany")
temp = list(tup)  #Here we are converting tuple into list
temp.append("Nepal")
temp.insert(3, "Pakistan")
temp.pop(1)
print(temp)
tup = tuple(temp)  #Here we are converting list into tuple
print(tup)

#We can create new tuple by concatenating two tuples
countries1 = ("India", "Nepal", "Pakistan", "Bangladesh", "China")
countries2 = ("Saudi Arabia", "UAE", "Oman", "Iran")
countries3 = countries1 + countries2
print(countries3)

#Methods in tuples
tup = (0, 1, 2, 3, 2, 3, 1, 3, 2)
print("The number of 3 present in tuple:", tup.count(3))  #It will give the number of occurrence of the given element
print("The first occurrence of the given element is at index:", tup.index(2, 3,len(tup)-1))
#Here we are finding the index of the first occurrence of given element in the given range i.e, index 3 to last index
"""

#fstring
"""
name = "Mustafa Kamran"
country = "India"
letter = f"My name is {name} and I am from {country}"
print(letter)

price = 49.09999
print(f"The price of the product is {price:.2f} in dollars")  #It will print the price upto 2 decimal value
"""

#docstring
"""
#It is a string literal that should be written just after the definition of the method
#It should always be first line
#It is not a comment line, because comment is totally ignored by interpreter but docstring is not ignored by interpreter
def square(n):
    '''
    This takes input n and return the square of n
    '''
    return n**2
print(square(5))
print(square.__doc__)  #It prints the string literals given in the methods
"""

#Kaun Banega Crorepati
'''
questions = [
"""What is the maximum length of a Python identifier?
a: "32"                     b: "16"
c: "128"                    d: "No fixed length is specified"
""",
"""What will be the output of the following code snippet? print(2**3 + (5 + 6)**(1 + 1))
a: "129"                    b: "8"
c: "121"                    d: "None of the above"
""",
"""How is a code block indicated in Python?"
a:"Brackets"                b: "Indentation"
c: "Key"                    d: "None of the above" 
""",
"""What will be the output of the following code snippet? print(type(5 / 2)) and print(type(5 // 2))
a: "float and int"          b: "int and float"
c: "float and float"        d: "int and int" 
""",
"""Which of the following types of loops are not supported in Python?
a: "for"                    b: "while"
c: "do-while"               d: "None of the above"
""",
"""Which of the following is the proper syntax to check if a particular element is present in a list?
a: "if ele in list"         b: "if not ele not in list"
c: "Both A and B"           d: "None of the above"
""",
"""Which of the following functions converts date to corresponding time in Python?
a: "strptime()"             b: "strftime()"
c: "Both A and B"           d: "None of the above"
""",
"""As what datatype are the *args stored, when passed into a function?
a: "list"                   b: "tuple"
c: "dictionary"             d: "None of the above"
""",
"""Which of the following blocks will always be executed whether an exception is encountered or not in a program?
a: "try"                    b: "except"
c: "finally"                d: "None of these"
""",
"""As what datatype are the *kwargs stored, when passed into a function?
a: "list"                   b: "tuple"
c: "dictionary"             d: "None of the above"
""",
]

answer = ["d", "a", "b", "a", "c", "c", "a", "b", "c", "c"]

winning_amount = ["Rs 10,000", "Rs 20,000", "Rs 40,000", "Rs 80,000", "Rs 1.6 Lakh", "Rs 3.2 Lakh", "Rs 6.4 Lakh", "12.5 Lakh", "25 Lakh", "5 Crore"]
# print(len(winning_amount))

for index, ques in enumerate(questions):
    print(f"Question {index + 1}")
    print(ques)

    guess = input("Enter you option a/b/c/d: ").lower()

    if guess == answer[index]:
        if index != 9:
            print("""
        Congratulation!!! You are right
        Moving on to the next question
        """)
            print(f"        You won {winning_amount[index]} so far!!!")
        else:
            print("""
        Congratulations!!! You won the game""")
            print(f"        Your total winning amount is {winning_amount[index]}")
        print("")
    else:
        print("""
        Sorry, You are wrong
        Better luck next time
        """)
        if index != 0:
            print(f"        Your total winning amount is {winning_amount[index-1]}")
            print("")
            break
        else:
            print(f"        Your total winning amount is 0")
            print("")
            break

print("Thanks for playing KBC!!!")
'''

#Recursion
#Factorial
"""
def factorial(num):
    if num == 0 or num == 1:
        return 1
    else:
        return num * factorial(num - 1)

print(factorial(5))
"""

#Fibonacci series
"""
def fibonacci(num):
    num1 = 0
    num2 = 1
    print(num1)
    print(num2)
    i = 2
    while i <= num:
        new_num = num1 + num2
        num1 = num2
        num2 = new_num
        print(new_num)
        i += 1

fibonacci(6)
"""

#Sets
"""
#It is an collection of well defined objects
#It is an unordered collection of data items
#It is enclosed by curly brackets
#It will print the data in random order, hence  we cannot access particular element using index value (set[index_value])
#It cannot store duplicate value
s1 = {1, 2, 3, 4, 5, 4, 6, 3, 1}
s2 = {"Kamran", 45, 56.9, True}

print(s1)
print(s2)

s3 = {}
print(type(s3))  #It will print dict
s4 = set()
print(type(s4))  #This is how we can create an empty set

#To print value of set using for loop:
for items in s2:
    print(items)
"""

#Sets method
"""
#Union and union_updates ->
cities1 = {"Tokyo", "Madrid", "Berlin", "Delhi"}
cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
print(cities1, cities2)
cities3 = cities1.union(cities2)  #It will print the values of both set but not the repeating one
print(cities3)
cities1.update(cities2)  #Here the value of both sets are updated in set1(cities1)
print(cities1, cities2)

#Intersection and Intersection_update
cities1 = {"Tokyo", "Madrid", "Berlin", "Delhi"}
cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
print(cities1, cities2)
cities3 = cities1.intersection(cities2)  #It will print the values that are common in both the sets
print(cities3)
cities2.intersection_update(cities1)  #Here the intersected values are updated in cities2
print(cities1, cities2)

#Symmetric difference
cities1 = {"Tokyo", "Madrid", "Berlin", "Delhi"}
cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
cities3 = cities1.symmetric_difference(cities2)  #It will print the values that are not common in between these sets
print(cities3)

#Difference and Difference_update
cities1 = {"Tokyo", "Madrid", "Berlin", "Delhi"}
cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
cities3 = cities1.difference(cities2)  #It will only print the values that are present only in cities1
print(cities3)

#isdisjoint
cities1 = {"Tokyo1", "Madrid1", "Berlin", "Delhi"}
cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
print(cities1.isdisjoint(cities2))  #It will check whether the elements present in both the sets are different or not

#issuperset
cities1 = {"Tokyo", "Madrid", "Berlin", "Delhi"}
cities2 = {"Seoul", "Kabul"}
print(cities1.issuperset(cities2))  #It will check whether the cities1 is superset of cities2 i.e, all elements of cities2 is present in cities1 or not

#issubset
cities1 = {"Tokyo", "Madrid", "Berlin", "Delhi"}
cities2 = {"Tokyo", "Berlin"}
print(cities2.issubset(cities1))  #It will check whether the cities2 is subset or cities1

#add method
cities1 = {"India", "Nepal", "Pakistan", "Bangladesh"}
cities1.add("Srilanka")  #It will add the value to the set
print(cities1)

#remove or discard method
cities1 = {"India", "Nepal", "Pakistan", "Bangladesh"}
cities1.remove("Nepal")  #It will remove the given element from the set, but raise error if the element is not present
print(cities1)
cities1.discard("Srilanka")  #It will do the same, but does not raise error if the element is not present
print(cities1)

#pop method
cities1 = {"India", "Nepal", "Pakistan", "Bangladesh"}
pop_item = cities1.pop()  #It will remove one element from the set, but don't know which, because sets are unordered
print(pop_item)

#del method
cities1 = {"India", "Nepal", "Pakistan", "Bangladesh"}
del cities1  #It will delete the given set

#clear method
cities1 = {"India", "Nepal", "Pakistan", "Bangladesh"}
cities1.clear()  #It will clear all the elements of the given set
print(cities1)

#to check element is present or not
cities1 = {"India", "Nepal", "Pakistan", "Bangladesh"}
if "Pakistan1" in cities1:
    print("It is present")
else:
    print("It is not present")
"""

#Dictionary
"""
#It is an ordered collection of data items.
#It stores values in the form of key and value
info = {'name' : 'Mustafa Kamran', 'age' : 24, 'eligible' : True}
print(info)
print(info['name'])  #Both will give the value attached to the name, but this will give error if the given key is not present
print(info.get('name1'))  #and this will return none value if the given key is not present
print(info.keys())  #It will give all the keys present in the dictionary
print(info.values())  #It will give all the values present in the dictionary

for key in info.keys():  #This is also used to iterate through the keys and values of the dictionary
    print(f"The value correspondence to the key {key} is {info[key]}")

print(info.items())  #This will print in the form of key and value
#We can also use ->
for key, value in info.items():
    print(f"The value correspondence to the key {key} is {value}")
"""

#Dictionary methods
"""
emp1 = {122 : 30, 222 : 50, 322: 67, 455 : 88}
emp2 = {344 : 56, 666 : 70}

#update method
emp1.update(emp2)  #It will add the items of emp2 to emp1
print(emp1)

#clear method
emp1.clear()  #It will clear all the elements of emp1 dictionary
print(emp1)

#pop method
pop_item = emp1.pop(122)  #It will pop out the value of given key
print(pop_item)
print(emp1)

#popitem method
pop_item = emp1.popitem()  #It will pop out the key pair of last item in the dictionary
print(pop_item)
print(emp1)

#del method
del emp1[222]
print(emp1)  #It will delete the key value pair of the given key
del emp1  #It will delete the entire given dictionary
"""

#for loop with else statement
"""
#When all the iteration of loop completed, then the else block will execute
for i in range(5):
    print(f"Iteration no. {i+1} in loop")
else:
    print("This is else block")

print("This is out of loop")

#If the loop is break using break statement, then else block will not execute
for i in range(6):
    if i == 3:
        break
    print(i+1)
else:
    print("This is else block")

print("This is out of loop")
"""

#Exception handling
"""
a = input("Enter a number: ")

try:
    for i in range(1, 11):
        print(f"{int(a)} * {i} = {int(a)*i}")
except IndexError as e:
    print(e)                        #We can add multiple except
except ValueError as e:
    print(e)

print("Lines after loop")
"""

#finally keyword
"""
def func():
    num = input("Enter a number: ")

    try:
        for i in range(1, 11):
            print(f"{int(num)} * {i} = {int(num)*i}")
        return 1
    except Exception as e:
        print(e)
        return 0
    finally:
        print("Program ends")

result = func()
print(result)
"""

#Raising custom errors
"""
num = input("Enter a number between 5 and 9: ")

if num == "Quit":
    print("Correct input")
elif int(num)<5 or int(num)>9:
    raise ValueError('Value should be "Quit" or between 5 to 9')
else:
    print("Correct input")
"""

#Shorthand if else statement
"""
a = 30
b = 300
print("A is greater than B") if a > b else print("A is equal to B") if a ==b else print("B is greater than A")
"""

#Enumerate function
"""
marks = [90, 77, 89, 88, 73, 66]

for index, mark in enumerate(marks):  #This function will give the index value of the list or tuple or string
    print(f"{index} : {mark}")

print("")

for index, mark in enumerate(marks, start=1):  #In this loop, index start from 1
    print(f"{index} : {mark}")
"""

#__name__=="__main__"
"""
import Kamran
Kamran.welcome()
"""






