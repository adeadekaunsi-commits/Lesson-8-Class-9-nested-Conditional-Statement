# Take input for the student that he can attend the exam or not
medical_cause = input("Did you have a medical cause? (Y/N): ").strip().upper()

# checking the user input and predicting output accordingly
if medical_cause == 'Y':  # condition 1 
    print("You are allowed")
else:
    # Take input of the attendance
    atten = int(input("Enter the attendance of the student: "))

    if atten >= 75:  # condition 2
        print("Allowed")
    else:
        print("Not Allowed")