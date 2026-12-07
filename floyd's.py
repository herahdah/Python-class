# Floyd's Triangle

n = int(input("Enter the number of rows: "))

number = 1

# Outer loop controls the rows
for i in range(1, n + 1):

    # Inner loop controls the numbers in each row
    for j in range(i):
        print(number, end=" ")
        number = number + 1

    print()