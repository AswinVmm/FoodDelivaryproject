from db import getConnection, closeConnection
from services.auth import register_admin, register_user
from services.restaurant import restaurant_profile
from services.customer import browse_restaurants

def admin(user_id):
    print("Choose an option:")
    print("1. Add a restaurant")
    print("2. Remove a restaurant")
    print("3. View all restaurants")
    print("4. Add a new User/Admin")
    print("5. Remove a User")
    print("6. View all Users")
    print("7. View all Orders")
    print("8. View all Customers")
    print("9. View all Restaurants Owners")
    print("10. View all Admins")
    print("11. View all Food Items")
    print("12. View all Reviews")

    choice = input("Enter your choice: ")
    if choice == "1":
        restaurant_name= input("Enter your restaurant name: ")
        restaurant_description = input("Enter your restaurant description: ")
        address = input("Enter your restaurant address: ")
        city = input("Enter your restaurant city: ")
        phone = input("Enter your restaurant phone: ")
        rating = float(input("Enter your restaurant rating: "))
        is_open = int(input("Is the restaurant open? (1 for yes/0 for no, default 1): ") or "1")
        restaurant_profile(user_id, restaurant_name, restaurant_description, address, city, phone, rating, is_open)
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            admin(user_id)
    elif choice == "2":
        remove_restaurant()
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            admin(user_id)
    elif choice == "3":
        browse_restaurants()
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            admin(user_id)
    elif choice == "4":
        add_user()
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            admin(user_id)
    elif choice == "5":
        remove_user()
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            admin(user_id)
    elif choice == "6":
        view_all_users()
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            admin(user_id)
    elif choice == "7":
        view_all_orders()
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            admin(user_id)
    elif choice == "8":
        view_all_customers()
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            admin(user_id)
    elif choice == "9":
        view_all_restaurant_owners()
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            admin(user_id)
    elif choice == "10":
        view_all_admins()
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            admin(user_id)
    elif choice == "11":
        view_all_food_items()
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            admin(user_id)
    elif choice == "12":
        view_all_reviews()
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            admin(user_id)

def remove_restaurant():
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        restaurant_id = input("Enter the restaurant ID to remove: ")
        query = "DELETE FROM restaurants WHERE id = %s"
        cursor.execute(query, (restaurant_id,))
        connection.commit()
        print("Restaurant removed successfully.")
    except Exception as e:
        print("Error occurred while removing restaurant:", e)
    finally:
        closeConnection(connection, cursor)

def add_user():
    print("Enter user details:")
    username = input("Enter username: ")
    email = input("Enter email: ")
    password = input("Enter password: ")
    phone = input("Enter phone number: ")
    
    print("Choose user type to add:")
    print("1. Customer")
    print("2. Restaurant Owner")
    print("3. Admin")

    choice = input("Enter your choice: ")
    if choice == "1":
        role = "customer"
        register_user(username, email, password, phone, role)
    elif choice == "2":
        role = "restaurant"
        register_user(username, email, password, phone, role)
    elif choice == "3":
        register_admin(username, email, password, phone)

def remove_user():
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        user_id = input("Enter the User ID to remove: ")
        query = "DELETE FROM users WHERE id = %s"
        cursor.execute(query, (user_id,))
        connection.commit()
        print("User removed successfully.")
    except Exception as e:
        print("Error occurred while removing User:", e)
    finally:
        closeConnection(connection, cursor)

def view_all_users():
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT id,user_name,email,phone,user_role,created_at FROM users")
        users = cursor.fetchall()
        if users:
            for user in users:
                print(
                    f"User ID: {user[0]} | Username: {user[1]} | Email: {user[2]} | Phone: {user[3]} | Role: {user[4]} | Created At: {user[5]}"
                )
                print("-"*40)
            choice = input("Do you want to filter by role? (yes/no): ").strip().lower()
            if choice == "yes":
                role = input(
                    "Enter role to filter by (customer, restaurant, or admin): "
                ).strip().lower()
                filtered_result = [user for user in users if user[4].lower() == role]
                if filtered_result:
                    for user in filtered_result:
                        print(
                            f"User ID: {user[0]} | Username: {user[1]} | Email: {user[2]} | "
                            f"Phone: {user[3]} | Role: {user[4]} | Created At: {user[5]}"
                        )
                        print("-" * 40)
                else:
                    print(f"No users found with role '{role}'.")
        else:
            print("No users found.")
    except Exception as e:
        print("Error occurred while retrieving users:", e)
    finally:
        closeConnection(connection, cursor)

def view_all_customers():
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT id,user_name,email,phone,created_at FROM users WHERE user_role = %s", ("customer",))
        customers = cursor.fetchall()
        if customers:
            for customer in customers:
                print(
                    f"Customer ID: {customer[0]} | Username: {customer[1]} | Email: {customer[2]} | Phone: {customer[3]} | Created At: {customer[4]}"
                )
                print("-" * 40)
        else:
            print("No customers found.")
    except Exception as e:
        print("Error occurred while retrieving customers:", e)
    finally:
        closeConnection(connection, cursor)

def view_all_restaurant_owners():
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None
    try:
        cursor = connection.cursor()
        cursor.execute(
            "SELECT id,user_name,email,phone,created_at FROM users WHERE user_role = %s",
            ("restaurant",),
        )
        owners = cursor.fetchall()
        if owners:
            for owner in owners:
                print(
                    f"Owner ID: {owner[0]} | Username: {owner[1]} | Email: {owner[2]} | Phone: {owner[3]} | Created At: {owner[4]}"
                )
                print("-" * 40)
        else:
            print("No restaurant owners found.")
    except Exception as e:
        print("Error occurred while retrieving restaurant owners:", e)
    finally:
        closeConnection(connection, cursor)

def view_all_admins():
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None
    try:
        cursor = connection.cursor()
        cursor.execute(
            "SELECT id,user_name,email,phone,created_at FROM users WHERE user_role = %s",
            ("admin",),
        )
        admins = cursor.fetchall()
        if admins:
            for admin in admins:
                print(
                    f"Admin ID: {admin[0]} | Username: {admin[1]} | Email: {admin[2]} | Phone: {admin[3]} | Created At: {admin[4]}"
                )
                print("-" * 40)
        else:
            print("No admins found.")
    except Exception as e:
        print("Error occurred while retrieving admins:", e)
    finally:
        closeConnection(connection, cursor)

def view_all_orders():
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT o.id,u.user_name,r.res_name,a.address,o.total_amount,o.order_status,o.payment_status,o.created_at FROM orders o INNER JOIN users u ON u.id = o.user_id INNER JOIN restaurants r ON r.id = o.restaurant_id INNER JOIN addresses a ON a.id = o.address_id")
        orders = cursor.fetchall()
        if orders:
            for order in orders:
                print(
                    f"Order ID: {order[0]} | User Name: {order[1]} | Restaurant Name: {order[2]} | Address: {order[3]} | Total Price: {order[4]} | Order Status: {order[5]} | Payment Status: {order[6]} | Order Time: {order[7]}"
                )
                print("-"*40)
        else:
            print("No orders found.")
    except Exception as e:
        print("Error occurred while retrieving orders:", e)
    finally:
        closeConnection(connection, cursor)

def view_all_food_items():
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT ft.id,r.res_name,c.category,food_name,food_description,price,is_available FROM food_items ft INNER JOIN restaurants r ON r.id = ft.restaurant_id INNER JOIN categories c ON c.id = ft.category_id")
        food_items = cursor.fetchall()
        if food_items:
            for food_item in food_items:
                print(
                    f"Food Item ID: {food_item[0]} | Restaurant name: {food_item[1]} | "
                    f"Category: {food_item[2]} | Food Name: {food_item[3]} | "
                    f"Description: {food_item[4]} | Price: {food_item[5]} | "
                    f"Available: {'yes' if food_item[6] == 1 else 'No'}"
                )
                print("-" * 40)
            choice = input("Do you want to sort by price? (yes/no): ").strip().lower()
            if choice == "yes":
                sorted_result = sorted(food_items, key=lambda item: item[5])
                for food_item in sorted_result:
                    print(
                        f"Food Item ID: {food_item[0]} | Restaurant Name: {food_item[1]} | "
                        f"Category: {food_item[2]} | Food Name: {food_item[3]} | "
                        f"Description: {food_item[4]} | Price: {food_item[5]} | "
                        f"Available: {'yes' if food_item[6] == 1 else 'No'}"
                    )
                    print("-" * 40)
        else:
            print("No food items found.")
    except Exception as e:
        print("Error occurred while retrieving food items:", e)
    finally:
        closeConnection(connection, cursor)

def view_all_reviews():
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT rv.id,u.user_name,r.res_name,order_id,rating,comment FROM reviews rv INNER JOIN  users u ON u.id = rv.user_id INNER JOIN restaurants r ON r.id = rv.restaurant_id")
        reviews = cursor.fetchall()
        if reviews:
            for review in reviews:
                print(
                    f"Review ID: {review[0]} | Username: {review[1]} | "
                    f"Restaurant: {review[2]} | Order ID: {review[3]} | "
                    f"Rating: {review[4]} | Comment: {review[5]}"
                )
                print("-" * 40)
        else:
            print("No reviews found.")
    except Exception as e:
        print("Error occurred while retrieving reviews:", e)
    finally:
        closeConnection(connection, cursor)
