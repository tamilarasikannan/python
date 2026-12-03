total_amount=int(input("Enter the Total Purchase Amount"))
if total_amount<=10000 and total_amount>5000:
    discount=0.2
    print("Discount is : ",discount)
elif total_amount<5000 and total_amount>=2000:
    discount=0.1
    print("Discount is : ",discount)
elif total_amount<2000:
    discount=0.05
    print("Discount is : ",dicount)
else: print("No Discount")
dis_rate=total_amount*discount
final_pay_amount=total_amount-dis_rate
print("discount amount : ",dis_rate)
print("Final Payable Amount : ",final_pay_amount)