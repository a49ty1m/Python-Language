# Reverse a string with slicing and check whether it is a palindrome.

text = "racecar"
# what happens is slicing allows you to extract a portion of a string by specifying a start index
print("Original string:", text)
reversed_text = text[::-1]#the "::-1" means start from the end and go backwards with a step of -1
print("Reversed string:", reversed_text)
if text == reversed_text:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")