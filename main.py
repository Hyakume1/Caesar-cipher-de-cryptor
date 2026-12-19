# This program will decrypt the famous Caesar's cipher by trying every combination,
# and matching it to a dictionary
# This cipher is for the english dictionary, which makes it 26 different combinations
# It follows the typycal  rule, which is E(x)=(x+n)mod26, punctuation stays the same
# The way the program works, it will decipher even if there are no space between
# words, or a delimiter
import nltk
from nltk.corpus import words
from pathlib import Path


def main():
    message = input("Enter the message that used Caesar's cipher: ")
    message_combination = generate_combinations(message)
    download_dictionary()
    search_dictionary(message_combination)
    show_results(message_combination)
    max_key(message_combination)


def max_key(data: dict):
    print("~" * 50)
    print("~" * 50)
    print("~" * 50)
    print("Most likely to be the message:\n")
    if not data:
        return None
    print(max(data, key=data.get))
    return None


# orders the list by amount of words matched, the top result would usually be the
# correct one
def show_results(message_combination: dict):
    sorted_message_combination = dict(
        sorted(
            message_combination.items(),
            key=lambda item: item[1],
            reverse=True,
        ),
    )
    for key in sorted_message_combination:
        print(f"Words found: {sorted_message_combination[key]}\n{key}")
        print("~" * 50)


# for each word in the dictionary, search the substring in the current combination
# being analyzed
# value goes up by 1 point if it's a match
def search_dictionary(message_combination: dict):
    for key in message_combination:
        lowered = key.lower() #key gets lowered so that capitalized words are recognized
        dictionary = iter(words.words())
        for word in dictionary:
            if word.lower() in lowered:
                message_combination[key] += 1


# checks if the dictionary is already downloaded, if it's not then it downloads it
def download_dictionary():
    data_dir = Path.home() / "nltk_data" / "corpora" / "words"
    if not data_dir.exists():
        nltk.download('words')


# generate all possible shifts in the cipher
# ex: A -> B +1 shift
#     A -> C +2 shift etc...
# the key in the dictionary is used for the message, the value are the amount of
# words in the dictionary found in the key
def generate_combinations(message):
    message_combinations = {message: 0}
    for i in range(1, 27):
        new_message = ""
        for character in message:
            if character.islower():
                new_message += chr((ord(character) - ord('a') + i) % 26 + ord('a'))
            elif character.isupper():
                new_message += chr((ord(character) - ord('A') + i) % 26 + ord('A'))
            else:
                new_message += character
        message_combinations[new_message] = 0

    return message_combinations


if __name__ == '__main__':
    main()
