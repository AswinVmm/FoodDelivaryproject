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

def browse_restaurants():
    connection = getConnection()
    if connection is None:
        print("Failed to connect to the database.")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM restaurants")
        restaurants = cursor.fetchall()
        for restaurant in restaurants:
            print(restaurant)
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
        query = "SELECT * FROM food_items WHERE food_name LIKE %s"
        cursor.execute(query, ('%' + food + '%',))
        results = cursor.fetchall()
        if results:
            for result in results:
                print(result)
        else:
            print("No results found.")
    except Exception as e:
        print("Error occurred while searching for food:", e)
    finally:
        closeConnection(connection, cursor)