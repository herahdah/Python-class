# Take input
n = int(input("Enter the number of rows: "))

# Outer loop for rows
for i in range(n):
    # Print spaces
    for j in range(n - i - 1):
        print(" ", end=" ")

    # Print stars
    for k in range(i + 1):
        print("*", end=" ")

    # Move to the next line
    print()