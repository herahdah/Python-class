# Input the base and exponent
base = int(input("Enter the base number: "))
exponent = int(input("Enter the exponent: "))

power = 1

# Calculate the power using a loop
for i in range(exponent):
    power = power * base

print("The answer is:", power)