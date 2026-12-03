employee_id="10cs100"
password="123abcd"
emp_id=input("Enter The Emploee ID")
if employee_id==emp_id:
    pwd=input("Enter the Password")
    if password==pwd:
        print("Access Generated")
        if not emp_id:
            print("Invalid users")