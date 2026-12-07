# Input a string
word = input("Enter a word: ")

reverse = ""

# Loop through the string in reverse order
for i in range(len(word) - 1, -1, -1):
    reverse = reverse + word[i]

print("Reversed string:", reverse)