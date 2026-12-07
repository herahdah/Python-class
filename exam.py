attendance = 80
fees_paid = True

if attendance >= 75:
    if fees_paid:
        print("You are eligible to write the exam.")
    else:
        print("Please pay your school fees.")
else:
    print("You are not eligible due to low attendance.")