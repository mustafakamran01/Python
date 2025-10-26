import string
import random
from re import Match

from pyexpat.errors import messages

option = int(input("""Enter your choice:
1. Coding
2. Decoding """))

match option:
    case 1:
        message = input("Enter your message: ")
        word_list = message.split()
        output = []

        for item in word_list:

            if len(item) >= 3:

                first_letter = item[0]
                message_without_first_character = item[1:]
                random_list = random.choices(string.ascii_letters, k = 6)
                new_message = random_list[0] + random_list[1] + random_list[2] + message_without_first_character + first_letter + random_list[3] + random_list[4] + random_list[5]
                output.append(new_message)

            else:
                reversed_string = item[::-1]
                output.append(reversed_string)

        new_string = " ".join(output)
        print(f'Here is your secret code: "{new_string}"')

    case 2:
        message = input("Enter your secret code: ")
        word_list = message.split()
        output = []

        for item in word_list:

            if len(item) < 3:
                reversed_string = item[::-1]
                output.append(reversed_string)

            else:
                item_without_random = item[3:-3]
                last_character = item_without_random[-1]
                new_item = last_character + item_without_random[:-1]
                output.append(new_item)

        new_string = " ".join(output)
        print(f'Here is your decrypted code: "{new_string}"')


