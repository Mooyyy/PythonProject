from DbConnection import DbConnection


dbcon = DbConnection()

# USER SELECTION
def menuSelection():
    sel = int(input("1.) View Records\n2.)Insert into Records\n\nEnter number of selected option: "))
    match sel:
        case 1:
            get_employees()
        case 2:
            insert_employees()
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
        INSERT INTO USER_TEST(EmployeeID, FirstName, LastName, Email, CreatedAt)
        VALUES ('', %s, %s, %s, '')
    """

    val = (firstName, LastName, email)
    connection.commit()

    print("User inserted successfully!")

    cursor.close()
    connection.close()

menuSelection()