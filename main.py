from db import getConnection, closeConnection
from services.auth import auth
from services.customer import customer
from services.restaurant import restaurant
from services.admin import admin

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
                "SELECT user_role, id FROM users WHERE email = %s",(user["email"],),
            )
            r = cursor.fetchone()
            role=r[0]
            user_id=r[1]
            print("User role is:", role)
            print("User ID is:", user_id)
            if role == "customer":
                customer(user_id)
            elif role == "restaurant":
                restaurant(user_id)
            elif role == "admin":
                admin(user_id)
            else:
                print("Invalid user role.")
        except Exception as e:
            print("Error occurred while fetching user role:", e)
        # finally:
        #     closeConnection(connection, cursor)