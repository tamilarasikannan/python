fee="paid"
att_per=int(input("Enter The Attendence Percentage "))
if att_per>=75:
    fees=input("Enter Examination Fees Paid : ")
    if fees==fee:
        print("Eligible for Examination ")
    else: print("Please Pay the examination Fees")
else: print("Not Elegible for Examination")
