from db import getConnection, closeConnection
from services.restaurant import view_menu

def customer(user_id):
    print("Choose an option:")
    print("1. Browse Restaurants")
    print("2. Search food")
    print("3. Place an order")
    print("4. View order history")
    print("5. View order status")
    print("6. Give reviews/ratings")
    choice = input("Enter your choice: ")
    if choice == "1":
        browse_restaurants()
        view_menu_choice = input("Do you want to view the menu of a restaurant? (yes/no): ")
        if view_menu_choice.lower() == "yes":
            restaurant_id = input("Enter the restaurant ID: ")
            view_menu(restaurant_id)
            place_order_choice = input("Want to place an order?(yes/no): ")
            if place_order_choice.lower() == "yes":
                place_order(user_id)
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            customer(user_id)
    elif choice == "2":
        food = input("Enter the food item you're looking for: ")
        search_food(food)
        place_order_choice = input("Want to place an order?(yes/no): ")
        if place_order_choice.lower() == "yes":
            place_order(user_id)
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            customer(user_id)
    elif choice == "3":
        place_order(user_id)
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            customer(user_id)
    elif choice == "4":
         view_order_history(user_id)
         menu_choice = input("Do you want to return to the main menu? (yes/no): ")
         if menu_choice.lower() == "yes":
            customer(user_id)
    elif choice == "5":
        view_order_status()
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            customer(user_id)
    elif choice == "6":
        give_reviews(user_id)
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            customer(user_id)

def browse_restaurants():
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        cursor.execute(
            "SELECT id, res_name, res_description, address, city, phone, rating, is_open "
            "FROM restaurants"
        )
        restaurants = cursor.fetchall()
        if not restaurants:
            print("No restaurants found.")
            return
        print("Restaurants:")
        for restaurant in restaurants:
            print(
                f"ID: {restaurant[0]}\n"
                f"Name: {restaurant[1]}\n"
                f"Description: {restaurant[2]}\n"
                f"Address: {restaurant[3]}, {restaurant[4]}\n"
                f"Phone: {restaurant[5]}\n"
                f"Rating: {restaurant[6]}\n"
                f"Open: {'Yes' if restaurant[7] else 'No'}"
            )
            print("-" * 40)
    except Exception as e:
        print("Error occurred while fetching restaurants:", e)
    finally:
        closeConnection(connection, cursor)

def search_food(food):
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        query = "SELECT ft.id,restaurant_id,c.category,food_name,food_description,price,is_available FROM food_items ft INNER JOIN categories c ON ft.category_id = c.id WHERE food_name LIKE %s"
        cursor.execute(query, ('%' + food + '%',))
        results = cursor.fetchall()
        if results:
            for result in results:
                print(f"ID: {result[0]}\n Restaurant ID: {result[1]}\n Category: {result[2]}\n Name: {result[3]}\n Description: {result[4]}\n Price: {result[5]}\n Available: {'Yes' if result[6]==1 else 'No'}")
                print("-" * 40)
        else:
            print("No results found.")
    except Exception as e:
        print("Error occurred while searching for food:", e)
    finally:
        closeConnection(connection, cursor)

def view_order_history(User_id):
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        user_id = User_id
        query = "SELECT o.id,r.res_name,o.total_amount,o.order_status,o.payment_status,o.created_at FROM orders o INNER JOIN restaurants r ON o.restaurant_id = r.id WHERE o.user_id = %s"
        cursor.execute(query, (user_id,))
        orders = cursor.fetchall()
        if not orders:
            print("No orders found for this user.")
            return
        print("Order History:")
        for order in orders:
            print(f"Order ID: {order[0]}, Restaurant Name: {order[1]}, Price: {order[2]}, Order Status: {order[3]}, Payment Status: {order[4]},Time: {order[5]}")
    except Exception as e:
        print("Error occurred while fetching order history:", e)
    finally:
        closeConnection(connection, cursor)

def view_order_status():
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        order_id = int(input("Enter your order ID: "))
        query = "SELECT o.id,r.res_name,o.total_amount,o.order_status,o.payment_status,o.created_at FROM orders o INNER JOIN restaurants r ON o.restaurant_id = r.id WHERE o.id = %s"
        cursor.execute(query, (order_id,))
        order = cursor.fetchone()
        if not order:
            print("No order found with this ID.")
            return
        print(f"Order ID: {order[0]}, Restaurant Name: {order[1]}, Price: {order[2]}, Order Status: {order[3]}, Payment Status: {order[4]},Time: {order[5]}")
    except Exception as e:
        print("Error occurred while fetching order status:", e)
    finally:
        closeConnection(connection, cursor)

def give_reviews(User_id):
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        user_id = User_id
        restaurant_id = int(input("Enter the restaurant ID: "))
        order_id = int(input("Enter your order ID: "))
        rating = int(input("Enter your rating (1-5): "))
        review = input("Enter your review: ")
        query = "INSERT INTO reviews (user_id, restaurant_id, order_id, rating, comment) VALUES (%s, %s, %s, %s, %s)"
        cursor.execute(query, (user_id, restaurant_id, order_id, rating, review))
        connection.commit()
        print("Review submitted successfully.")
    except Exception as e:
        print("Error occurred while submitting review:", e)
    finally:
        closeConnection(connection, cursor)

def place_order(User_id):
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        user_id = User_id
        restaurant_id = int(input("Enter the restaurant ID: "))
        address = input("Enter your address: ")
        city = input("Enter your city: ")
        state = input("Enter your state: ")
        pin_code = input("Enter your pin code: ")
        food_item_id = int(input("Enter the food item ID: "))
        quantity = int(input("Enter the quantity: "))
        cursor.execute("SELECT price FROM food_items WHERE id = %s", (food_item_id,))
        price = cursor.fetchone()[0]
        total_amount = quantity * price
        print(f"Total amount: {total_amount}")
        order_status = "Pending"
        payment_status = "Pending"
        if not makePayment():
            # print("Order not placed due to payment failure.")
            # connection.rollback()
            # return
            pass
        else:
            payment_status = "Paid"
            order_status = "Confirmed"
        query_address = "INSERT INTO addresses (user_id, address, city, state, pincode) VALUES (%s, %s, %s, %s, %s)"
        cursor.execute(query_address, (user_id, address, city, state, pin_code))
        address_id = cursor.lastrowid
        query = "INSERT INTO orders (user_id, restaurant_id, address_id, total_amount, order_status, payment_status) VALUES (%s, %s, %s, %s, %s, %s)"
        cursor.execute(query, (user_id, restaurant_id, address_id, total_amount, order_status, payment_status))
        order_id = cursor.lastrowid
        query_items = "INSERT INTO order_items (order_id, food_item_id, quantity, price) VALUES (%s, %s, %s, %s)"
        cursor.execute(query_items, (order_id, food_item_id, quantity, price))
        connection.commit()

        if payment_status == "Paid":
           print("Order placed successfully.")
        else:
           print("Order is pending due to payment failure. Please try again.")
    except Exception as e:
        print("Error occurred while placing order:", e)
    finally:
        closeConnection(connection, cursor)

def makePayment():
    make_payment = input("Do you want to make a payment for this order? (yes/no): ")
    if make_payment.lower() != "yes":
        print("Payment not made.")
        return False
    input("Enter your payment method (e.g., credit card, PayPal): ")
    print("Payment successful.")
    return True
        