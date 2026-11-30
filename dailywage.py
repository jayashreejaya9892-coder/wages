emp_name=input("Enter employee name:")
wage=int(input("enter daily wage: "))
no_working_days=int(input("Enter no. working days:"))

payable_wages= wage*no_working_days
payable_wages=payable_wages+200

print("Name:",emp_name)
print("Wages:",wage)
print("working days:",no_working_days)
print("Total wages:",payable_wages)