# Input a number
number = int(input("Enter a number: "))

original = number
total = 0

# Count the number of digits
digits = len(str(number))

# Calculate the sum of digits raised to the power
while number > 0:
    digit = number % 10
    total = total + digit ** digits
    number = number // 10

# Check if it is an Armstrong number
if total == original:
    print(original, "is an Armstrong number.")
else:
    print(original, "is not an Armstrong number.")