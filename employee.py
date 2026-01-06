from db_connection import get_connection

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        emp_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        phone TEXT,
        department TEXT,
        role TEXT,
        salary REAL,
        date_of_joining TEXT,
        status TEXT
    )
    """)

    conn.commit()
    conn.close()


def add_employee(emp):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
        INSERT INTO employees
        (name, email, phone, department, role, salary, date_of_joining, status)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, emp)

        conn.commit()
        print("✅ Employee added successfully!")

    except Exception as e:
        print("❌ Error:", e)

    finally:
        conn.close()


def view_employees():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees")
    records = cursor.fetchall()

    conn.close()
    return records


def search_employee(emp_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees WHERE emp_id = ?", (emp_id,))
    record = cursor.fetchone()

    conn.close()
    return record


def update_employee(emp_id, salary):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE employees
    SET salary = ?
    WHERE emp_id = ?
    """, (salary, emp_id))

    conn.commit()

    if cursor.rowcount > 0:
        print("✅ Employee updated successfully!")
    else:
        print("❌ Employee not found!")

    conn.close()


def delete_employee(emp_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM employees WHERE emp_id = ?", (emp_id,))
    conn.commit()

    if cursor.rowcount > 0:
        print("✅ Employee deleted successfully!")
    else:
        print("❌ Employee not found!")

    conn.close()
