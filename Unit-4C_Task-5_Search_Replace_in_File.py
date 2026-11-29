with open("sample.txt", "r") as file:
    content = file.read()

old_word = input("Enter word to replace: ")
new_word = input("Enter new word: ")

content = content.replace(old_word, new_word)

with open("sample.txt", "w") as file:
    file.write(content)

print("Word replaced successfully")
print(content)