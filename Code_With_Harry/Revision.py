import random
import string

option = int(input("""
Enter your choice: 
1. Coding
2. Decoding
"""))

match option:
    case 1:
        message = input("Enter your message:")
        message_list = message.split(" ")
        output = []

        for word in message_list:
            if len(word) >= 3:
                first_letter = word[0]
                random_letters = random.choices(string.ascii_letters, k = 6)
                new_word = random_letters[0] + random_letters[1] + random_letters[2] + word[1:] + first_letter + random_letters[3] + random_letters[4] + random_letters[5]
                output.append(new_word)
            else:
                new_word = word[::-1]
                output.append(new_word)

        new_message = ' '.join(output)
        print(new_message)

    case 2:
        message = input("Enter your message:")
        message_list = message.split(" ")
        output = []

        for word in message_list:
            if len(word) < 3:
                new_word = word[::-1]
                output.append(new_word)
            else:
                word_without_random = word[3:-3]
                last_character = word_without_random[-1]
                new_word = last_character + word_without_random[:-1]
                output.append(new_word)

        new_message = ' '.join(output)
        print(new_message)

