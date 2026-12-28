from DbConnection import DbConnection

dbcon = DbConnection()

# USER SELECTION
def menuSelection():
    sel = int(input("1.) View Records\n2.) Insert into Records\n3.) Update Employee record\n4.) Delete Employee Record\n\nEnter number of selected option: "))
    match sel:
        case 1:
            get_employees()
        case 2:
            insert_employees()
        case 3:
            update_employees()
        case 4:
            delete_employees()
        case _:
            print("Invalid Selection")

# SELECT * RECORD FROM USER_TEST TBL
def get_employees():
    connection = dbcon.connect()

    print("Getting employees....")
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM User_Test")
    results = cursor.fetchall()
    for users in results:
        print(users)

    cursor.close()
    connection.close()

# INSERT RECORD INTO USER_TEST TBL
def insert_employees():
    connection = dbcon.connect()
    cursor = connection.cursor()

    firstName = input("Enter First Name: ")
    LastName = input("Enter Last Name: ")
    email = input("Enter Email: ")

    sql="""
        INSERT INTO User_Test(FirstName, LastName, Email)
        VALUES (%s, %s, %s)
    """

    val = (firstName, LastName, email)
    cursor.execute(sql, val)
    connection.commit()

    print("User inserted successfully!")
    print("Generated Employee ID: ", cursor.lastrowid)

    cursor.close()
    connection.close()

# UPDATE RECORD IN USER_TEST TBL
def update_employees():
    connection = dbcon.connect()
    cursor = connection.cursor()

    empID = input("Enter Employee ID to update: ")
    firstName = input("Enter new First Name: ")
    LastName = input("Enter new Last Name: ")
    email = input("Enter new Email: ")

    sql="""
        UPDATE User_Test
        SET FirstName=%s, LastName=%s, Email=%s
        WHERE EmployeeID=%s
    """

    val = (firstName, LastName, email, empID)
    cursor.execute(sql, val)
    connection.commit()

    print("User updated successfully!")

    cursor.close()
    connection.close()

# DELETE RECORD IN USER_TEST TBL
def delete_employees():
    connection = dbcon.connect()
    cursor = connection.cursor()

    empID = input("Enter Employee ID to delete: ")

    sql="""
        DELETE FROM User_Test
        WHERE EmployeeID=%s"""

    val = (empID,)

    cursor.execute(sql, val)
    connection.commit()

    if cursor.rowcount > 0:
        print("User deleted successfully!")
    else:
        print("No user found with the given Employee ID.")

    cursor.close()
    connection.close()

menuSelection()