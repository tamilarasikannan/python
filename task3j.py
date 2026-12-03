acc_bal=int(input("Enter The Account Balance  "))
if acc_bal>=500:
    acc_status="active"
    print("The Account is Active ")
    withdraw_amount=int(input("Enter The Withdrawal Amount : "))
    if withdraw_amount<=acc_bal:
        print("Sufficient Balance is Available")
    # else: print("Sufficient Balance is Not Available")
    rem_bal=acc_bal-withdraw_amount
    print("The Remaining Balance is : " ,rem_bal)
else: print("The Account is Not Active")