print("***HOW MANY WORDS AND LETTERS DOES YOUR PARAGRAPH HAS?***")
paragraph = input("write down a paragraph: ")
words = paragraph.split(" ")
print("number of words:",len(words))

letters = []
for letter in paragraph:
     if letter != " ":
          letters.append(letter)
print(len(letters))

