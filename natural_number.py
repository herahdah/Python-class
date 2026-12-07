# Input a natural number
n = int(input("Enter a natural number: "))

total = 0

# Calculate the sum using a loop
for i in range(1, n + 1):
    total = total + i

print("Sum of natural numbers =", total)