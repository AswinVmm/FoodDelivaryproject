from db import getConnection, closeConnection

def restaurant(user_id):
    print("Choose an option:")
    print("1. Create restaurant profile")
    print("2. Add food items")
    print("3. Update food items")
    print("4. Delete food items")
    print("5. View Menu")
    print("6. View orders")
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
            restaurant(user_id)
    elif choice == "2":
        add_food_items(user_id)
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            restaurant(user_id)
    elif choice == "3":
        update_food_items(user_id)
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            restaurant(user_id)
    elif choice == "4":
        delete_food_items()
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            restaurant(user_id)
    elif choice == "5":
        view_menu(user_id)
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            restaurant(user_id)
    elif choice == "6":
        view_orders(user_id)
        menu_choice = input("Do you want to return to the main menu? (yes/no): ")
        if menu_choice.lower() == "yes":
            restaurant(user_id)

def restaurant_profile(user_id, restaurant_name, restaurant_description, address, city, phone, rating, is_open):
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        owner_id = user_id
        if not owner_id:
            print("Owner not found.")
            return
        cursor.execute("INSERT INTO restaurants (owner_id,res_name,res_description,address,city,phone ,rating , is_open) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)", (owner_id[0], restaurant_name, restaurant_description, address, city, phone, rating, is_open))
        connection.commit()
        print("Restaurant profile created successfully.")
    except Exception as e:
        print("Error occurred while creating restaurant profile:", e)
    finally:
        closeConnection(connection, cursor)

def add_food_items(user_id):
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT id FROM restaurants WHERE owner_id = %s", (user_id,))
        restaurant_id = cursor.fetchone()[0]
        category_id = int(input("Enter the category ID for the food item(1 for veg/2 for non-veg): "))
        food_name = input("Enter food name: ")
        food_description = input("Enter food description: ")
        price = float(input("Enter food price: "))
        is_available = int(input("Is the food item available? (1 for yes/0 for no): ")or "1")
        query = "INSERT INTO food_items (restaurant_id, category_id, food_name, food_description, price, is_available) VALUES (%s, %s, %s, %s, %s, %s)"
        cursor.execute(query, (restaurant_id, category_id, food_name, food_description, price, is_available))
        connection.commit()
        print("Food item added successfully.")
    except Exception as e:
        print("Error occurred while adding food item:", e)
    finally:
        closeConnection(connection, cursor)

def update_food_items(user_id):
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT id FROM restaurants WHERE owner_id = %s", (user_id,))
        restaurant_id = cursor.fetchone()[0]
        choice = input("Do you want to update all details of the food item or just specific ones? (Enter 0 for all or 1 for specific): ")
        if choice == "0":
            food_id = int(input("Enter the food item ID: "))
            category_id = int(input("Enter the new category ID for the food item(1 for veg/2 for non-veg): "))
            food_name = input("Enter the new food name: ")
            food_description = input("Enter the new food description: ")
            price = float(input("Enter the updated food price: "))
            is_available = int(input("Is the food item available? (1 for yes/0 for no): ")or "1")
            query = "UPDATE food_items SET restaurant_id = %s, category_id = %s, food_name = %s, food_description = %s, price = %s, is_available = %s WHERE id = %s"
            cursor.execute(query, (restaurant_id, category_id, food_name, food_description, price, is_available, food_id))
            connection.commit()
            print("Food item updated successfully.")
        elif choice == "1":
            food_id = int(input("Enter the food item ID: "))
            print("Choose the field to update:")
            print("1. Category ID")
            print("2. Food Name")
            print("3. Food Description")
            print("4. Price")
            print("5. Availability")
            
            field_choice = input("Enter your choice: ")
           
            if field_choice == "1":
                new_value = int(input("Enter the new category ID for the food item(1 for veg/2 for non-veg): "))
                query = "UPDATE food_items SET category_id = %s WHERE id = %s"
                cursor.execute(query, (new_value, food_id))
            elif field_choice == "2":
                new_value = input("Enter the new food name: ")
                query = "UPDATE food_items SET food_name = %s WHERE id = %s"
                cursor.execute(query, (new_value, food_id))
            elif field_choice == "3":
                new_value = input("Enter the new food description: ")
                query = "UPDATE food_items SET food_description = %s WHERE id = %s"
                cursor.execute(query, (new_value, food_id))
            elif field_choice == "4":
                new_value = float(input("Enter the updated food price: "))
                query = "UPDATE food_items SET price = %s WHERE id = %s"
                cursor.execute(query, (new_value, food_id))
            elif field_choice == "5":
                new_value = int(input("Is the food item available? (1 for yes/0 for no): ")or "1")
                query = "UPDATE food_items SET is_available = %s WHERE id = %s"
                cursor.execute(query, (new_value, food_id))
            else:
                print("Invalid choice.")
                return
            connection.commit()
            print("Food item updated successfully.")
    except Exception as e:
        print("Error occurred while updating food item:", e)
    finally:
        closeConnection(connection, cursor)

def delete_food_items():
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        food_id = int(input("Enter the food item ID to delete: "))
        query = "DELETE FROM food_items WHERE id = %s"
        cursor.execute(query, (food_id,))
        connection.commit()
        print("Food item deleted successfully.")
    except Exception as e:
        print("Error occurred while deleting food item:", e)
    finally:
        closeConnection(connection, cursor)

def view_menu(user_id):
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT id FROM restaurants WHERE owner_id = %s", (user_id,))
        restaurant_id = cursor.fetchone()[0]
        query = "SELECT * FROM food_items WHERE restaurant_id = %s"
        cursor.execute(query, (restaurant_id,))
        food_items = cursor.fetchall()
        if not food_items:
            print("No food items found for this restaurant.")
            return
        print("Food Items:")
        for item in food_items:
            print(f"ID: {item[0]}, Name: {item[3]}, Description: {item[4]}, Price: {item[5]}, Available: {'Yes' if item[6] else 'No'}")
    except Exception as e:
        print("Error occurred while fetching menu:", e)
    finally:
        closeConnection(connection, cursor)

def view_orders(user_id):
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT id FROM restaurants WHERE owner_id = %s", (user_id,))
        restaurant_id = cursor.fetchone()[0]
        query = "SELECT o.id,u.id,a.address,ft.food_name,ot.quantity,o.total_amount,o.order_status,o.payment_status,o.created_at FROM orders o INNER JOIN users u ON o.user_id = u.id INNER JOIN addresses a ON o.address_id = a.id INNER JOIN order_items ot ON o.id = ot.order_id INNER JOIN food_items ft ON ot.food_item_id = ft.id WHERE o.restaurant_id = %s"
        cursor.execute(query, (restaurant_id,))
        orders = cursor.fetchall()
        if not orders:
            print("No orders found for this restaurant.")
            return
        print("Orders:")
        for order in orders:
            print(f"Order ID: {order[0]}, Customer ID: {order[1]}, Address: {order[2]}, Food Item: {order[3]}, Quantity: {order[4]}, Total Price: {order[5]},Order Status: {order[6]}, Payment Status: {order[7]}, Order Time: {order[8]}")
            print("-" * 40)
    except Exception as e:
        print("Error occurred while fetching orders:", e)
    finally:
        closeConnection(connection, cursor)