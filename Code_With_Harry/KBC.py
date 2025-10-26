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