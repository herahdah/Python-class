# Age Eligibility Checker



age = int(input("Enter your age: "))
print()

if age >= 18:
    print("You are eligible to ride a bike or car.")

    choice = int(input("Choose 1 for Bike or 2 for Car: "))

    if choice == 1:
        print("You can ride a bike.")
    elif choice == 2:
        print("You can ride a car.")
    else:
        print("Invalid vehicle choice.")

else:
    if age >= 16:
        print("You are eligible to ride a bike only.")
    else:
        print("You are too young to ride.")

print()
print("Thank you for using the Ride Age Checker!")