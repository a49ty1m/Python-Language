# Count the vowels, consonants, digits, spaces, and special characters in a user-entered string.

sentence = "I'm Smylo 295 this is a test of vowels and consonants!"

def check(sentence):
    vowels = 0
    consonants = 0
    digits = 0
    spaces = 0
    special_characters = 0
    
    for char in sentence:
        if char.lower() in "aeiou":
            vowels += 1
        elif char.lower() in "bcdfghjklmnpqrstvwxyz":
            consonants += 1
        elif char.isdigit():
           digits += 1
        elif char.isspace():
            spaces += 1
        else:
            special_characters += 1

    print("Vowels:", vowels)
    print("Consonants:", consonants)
    print("Digits:", digits)
    print("Spaces:", spaces)
    print("Special Characters:", special_characters)          

check(sentence)