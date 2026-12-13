from db import getConnection, closeConnection

def auth():
    print("Welcome to the Food Delivery App!")
    print("Choose an option:")
    print("1. Login")
    print("2. Register")
    choice = input("Enter your choice: ")
    if choice == "1":
        name = input("Enter your username: ")
        password = input("Enter your password: ")
        user = authenticate_user(name, password)
        if user:
            print("Login successful!")
            return {"email": user[0]}
    elif choice == "2":
        username = input("Enter your username: ")
        email = input("Enter your email: ")
        password = input("Enter your password: ")
        phone = input("Enter your phone number: ")
        role = input("Enter your role: ")
        if register_user(username, email, password, phone, role):
            return {"email": email}

def authenticate_user(username, password):
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        query = "SELECT email FROM users WHERE user_name = %s AND user_password = %s"
        cursor.execute(query, (username, password))
        user = cursor.fetchone()
        return user if user else None
    except Exception as e:
        print("Error occurred while authenticating user:", e)
        return False
    finally:
        closeConnection(connection, cursor)

def register_user(username,email, password, phone, role):
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        query = "INSERT INTO users (user_name, email, user_password, phone, user_role) VALUES (%s, %s, %s, %s, %s)"
        cursor.execute(query, (username, email, password, phone, role))
        connection.commit()
        print("User registered successfully!")
        return auth()
    except Exception as e:
        print("Error occurred while registering user:", e)
    finally:
        closeConnection(connection, cursor)

def register_admin(username, email, password, phone):
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        role="admin"
        query = "INSERT INTO users (user_name, email, user_password, phone, user_role) VALUES (%s, %s, %s, %s, %s)"
        cursor.execute(query, (username, email, password, phone, role))
        connection.commit()
        print("Admin registered successfully!")
        return auth()
    except Exception as e:
        print("Error occurred while registering admin:", e)
    finally:
        closeConnection(connection, cursor)