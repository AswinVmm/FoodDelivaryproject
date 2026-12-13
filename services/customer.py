from db import getConnection, closeConnection
from services.restaurant import restaurant

def customer():
    print("Choose an option:")
    print("1. Browse Restaurants")
    print("2. Search food")
    print("3. View order history")
    print("4. View order status")
    print("5. Give reviews/ratings")
    choice = input("Enter your choice: ")
    if choice == "1":
        browse_restaurants()
    elif choice == "2":
        food = input("Enter the food item you're looking for: ")
        search_food(food)
    elif choice == "3":
         view_order_history()
    elif choice == "4":
        view_order_status()
    elif choice == "5":
        give_reviews()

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

def view_order_history():
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        user_id = int(input("Enter your user ID: "))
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

def give_reviews():
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        user_id = int(input("Enter your user ID: "))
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

def place_order():
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        user_id = int(input("Enter your user ID: "))
        restaurant_id = int(input("Enter the restaurant ID: "))
        address = input("Enter your address: ")
        food_item_id = int(input("Enter the food item ID: "))
        quantity = int(input("Enter the quantity: "))
        total_amount = float(input("Enter the total amount: "))
        order_status = "Pending"
        payment_status = "Pending"
        query = "INSERT INTO orders (user_id, restaurant_id, address_id, total_amount, order_status, payment_status) VALUES (%s, %s, %s, %s, %s, %s)"
        cursor.execute(query, (user_id, restaurant_id, address_id, total_amount, order_status, payment_status))
        order_id = cursor.lastrowid
        query_items = "INSERT INTO order_items (order_id, food_item_id, quantity) VALUES (%s, %s, %s)"
        cursor.execute(query_items, (order_id, food_item_id, quantity))
        connection.commit()
        print("Order placed successfully.")
    except Exception as e:
        print("Error occurred while placing order:", e)
    finally:
        closeConnection(connection, cursor)