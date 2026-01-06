from employee import (
    create_table,
    add_employee,
    view_employees,
    search_employee,
    update_employee,
    delete_employee
)

def menu():
    print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Search Employee by ID")
    print("4. Update Employee Salary")
    print("5. Delete Employee")
    print("6. Exit")


def main():
    create_table()

    while True:
        menu()
        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            name = input("Name: ")
            email = input("Email: ")
            phone = input("Phone: ")
            department = input("Department: ")
            role = input("Role: ")
            salary = float(input("Salary: "))
            doj = input("Date of Joining (YYYY-MM-DD): ")
            status = input("Status (Active/Inactive): ")

            emp = (name, email, phone, department, role, salary, doj, status)
            add_employee(emp)

        elif choice == '2':
            employees = view_employees()
            print("\n--- Employee List ---")
            for emp in employees:
                print(emp)

        elif choice == '3':
            emp_id = int(input("Enter Employee ID: "))
            emp = search_employee(emp_id)
            print(emp if emp else "❌ Employee not found!")

        elif choice == '4':
            emp_id = int(input("Enter Employee ID: "))
            salary = float(input("Enter new salary: "))
            update_employee(emp_id, salary)

        elif choice == '5':
            emp_id = int(input("Enter Employee ID: "))
            delete_employee(emp_id)

        elif choice == '6':
            print("👋 Exiting Employee Management System")
            break

        else:
            print("❌ Invalid choice! Try again.")


if __name__ == "__main__":
    main()
