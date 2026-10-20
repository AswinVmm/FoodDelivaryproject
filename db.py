import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os

load_dotenv()

def getConnection():
    try:
        connection = mysql.connector.connect(
           host=os.getenv("dbhost"),
            port=int(os.getenv("dbPORT")),
            database=os.getenv("dbname"),
            user=os.getenv("dbuser"),
            password=os.getenv("dbpassword")
        )

        if connection.is_connected():
            print("Connection to MySQL database was successful !")
            return connection
    except Error as e:
        print("Error while connecting to MySQL:", e)
        return None

def closeConnection(connection, cursor=None):
    if cursor:
        cursor.close()
    if connection and connection.is_connected():
        connection.close()
        print("MySQL connection is closed")