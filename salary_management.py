from salary_database import *
class SalaryManagement:
    def __init__(self):
        self.data = Database()
        self.menu() 
    def add_employee(self):
        print("======Login=======")
        user_name=input("enter user name:")
        password=input("enter password:")
        print("============= ADD EMPLOYEE =============\n")
        emp_id = int(input("Enter Employee ID: "))
        name= input("Enter Employee Name: ")
        salary = int(input("Enter Salary: "))
        self.data.insert(emp_id, name, salary) 
        self.data.display()
    def remove_employee(self):
        emp_id = int(input("Enter Employee ID to remove: "))
        self.data.delete(emp_id) 
    def update_salary(self):
        print("========== UPDATE SALARY ==========")
        emp_id = int(input("Enter Employee ID to update: "))
        salary = int(input("Enter new salary: "))
        self.data.update(emp_id, salary) 
        self.view_salaries()
    def view_salaries(self):
        print("========= SALARY RECORDS =========")
        self.data.display()  
    def menu(self):
        while True:
            print("========= SALARY MANAGEMENT SYSTEM =========")
            print("\n1. Add employee\n2. View Salaries\n3. Remove employee\n4. Update Salary\n5. Exit")
            choice = int(input("Enter an option: "))
            if choice == 1:
                self.add_employee()
            elif choice == 2:
                self.view_salaries()
            elif choice == 3:
                self.remove_employee()
            elif choice == 4:
                self.update_salary()
            elif choice == 5:
                print("Exiting the system...")
                break
            else:   print("Invalid option! Try again.")
obj = SalaryManagement()
