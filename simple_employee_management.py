employees = ["ali","abbas","mohammad","zahra","hamid"]
choice =input("do you want to add an employee?(yes/no).").lower()
if choice == "yes":
    new_employee_name = input("please enter your employee name .").lower()
    employees.append(new_employee_name)
    print("employee has been successfully added to your list.")
    print(f"here is your employee list {employees}")
elif choice == "no":
    print(f"here is your list {employees}")
else:
    print("ERROR!. invalid choice!")

choice2 = input("Do you want to remove an employee?(yes/no)").lower()
if choice2 == "yes":
    employee_remove_name = input("which employee you want to remove?")
    if employee_remove_name in employees:
     employees.remove(employee_remove_name)
    else:
       print("employee not found!")
elif choice2 == "no":
    print(f"here is your list {employees}")
else:
   print("invalid choice!")

choice3 = input("Do you want to search for an employee?(yes/no)").lower()
if choice3 == "yes":
   name = input("please enter your employee name.").lower()
   if name in employees:
      print(f"{name}is found from your search.")
   else:
      print("employee not found!")

print(f"your final list is {employees}")
print(f"you have{len(employees)} employees .")

      
