from db import getConnection, closeConnection
from services.auth import auth
from services.customer import customer
from services.restaurant import restaurant

user = auth()
if user:
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
    else:
        cursor = None
        try:
            cursor = connection.cursor()
            cursor.execute(
                "SELECT user_role FROM users WHERE email = %s",
                (user["email"],),
            )
            r = cursor.fetchone()
            role=r[0]
            print("User role is:", role)
            if role == "customer":
                customer()
            elif role == "restaurant":
                restaurant()
            else:
                print("Invalid user role.")
        except Exception as e:
            print("Error occurred while fetching user role:", e)
        finally:
            closeConnection(connection, cursor)