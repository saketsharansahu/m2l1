#using nested if 
medical_cause = input("do you have any medical cause (y/n)")
if medical_cause == "y":
    print("you are allowed for exam")
else:
    attendance = int(input("enter your attendence"))
    if attendance >= 75:
        print("you are allowed for exam")
    else:
        print("you are not allowed for exam")
        

