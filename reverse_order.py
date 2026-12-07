# Input a number
number = int(input("Enter a number: "))

reverse = 0

# Reverse the number using a while loop
while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number = number // 10

print("Reversed number:", reverse)