# Given a sentence, demonstrate `upper`, `lower`, `title`, `replace`, `split`, `join`, `find`, `count`, `startswith`, `endswith`, and `strip`.

sentence = "             Hi I'm Smylo This is A Test String Sentense"

print(sentence.upper())
print(sentence.lower())
print(sentence.title())
print(sentence.replace("Test", "Best"))
print(sentence.split())
print("-=-=-=--=".join(sentence.split()))
print(sentence.find("String"))
print(sentence.count("String"))
print(sentence.startswith("String"))
print(sentence.endswith("String"))
print(sentence.strip())
