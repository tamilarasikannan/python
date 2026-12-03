user_role1="admin"
user_role2="manager"
user_role3="employee"
user_role4="unknown"
users_role=input("Enter the User's Role : ")
print("Full Access Granted") if user_role1==users_role else print("Manager Access Granted") if user_role2==users_role else print("Emploee Access Granted") 
if user_role4==users_role:
    pass
else: print("Unknown Access")