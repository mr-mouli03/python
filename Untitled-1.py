list = "this is a program language"
words = list.split(" ")
print(words)
for i in words:
    reversed = i[::-1]
    print(reversed, end=" ")