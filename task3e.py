age=int(input("Enter the Age: "))
qu_per=int(input("Enter the Qualification Percentage : "))
if (age==21 or age>=21) and (qu_per==70 or qu_per>=70):
    print("The Candidate is Eligible for Interview ")
else: print("The Candidate is Not Eligible For Interview")