# Input a word
word = input("Enter a word: ")

# Loop through each character
for i in range(len(word)):
    count = 0

    # Count how many times the character appears
    for j in range(len(word)):
        if word[i] == word[j]:
            count = count + 1

    # Print each character only once
    if word.find(word[i]) == i:
        print(word[i], "=", count)