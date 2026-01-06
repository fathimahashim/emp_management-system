from employee import create_table, add_employee

def test_add_employee():
    create_table()
    emp = (
        "Test User",
        "test@example.com",
        "9999999999",
        "Testing",
        "Tester",
        30000,
        "2025-01-01",
        "Active"
    )
    add_employee(emp)
