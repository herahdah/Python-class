bill_paid = False
deadline_passed = True

if bill_paid:
    print("Your electricity bill is paid.")
else:
    if deadline_passed:
        print("Your electricity has been disconnected.")
    else:
        print("Please pay your electricity bill before the deadline.")