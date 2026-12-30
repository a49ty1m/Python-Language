# Print the first, last, and middle character of a string using positive and negative indexing.

text = "Hello, World!"
# what happens is in positive indexing, the index starts from 0 and goes up to the length of the string minus one. So the first character is at index 0, the last character is at index len(text) - 1, and the middle character is at index len(text) // 2.
# In negative indexing, the index starts from -1 and goes down to -len(text). So the first character is at index -len(text), the last character is at index -1, and the middle character is at index -(len(text) // 2) - 1.
print("First character (positive index):", text[0])
print("Last character (positive index):", text[len(text) - 1])
print("Middle character (positive index):", text[len(text) // 2])

print("First character (negative index):", text[-len(text)])
print("Last character (negative index):", text[-1])
print("Middle character (negative index):", text[-(len(text) // 2) - 1])