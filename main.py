import mysql.connector
from mysql.connector import Error
import sshtunnel

import windowUtils as winUtils
import windowSubUtils as subUtils

# SSH and MySQL credentials
SSH_HOST = "74.235.108.59"
SSH_USER = "azureuser"
SSH_PASSWORD = "AvengersGo!!"
MYSQL_HOST = "127.0.0.1"
MYSQL_PORT = 3306
MYSQL_USER = "my.robenoltl2"
MYSQL_PASSWORD = "9844$me4s"
MYSQL_DATABASE = "my_robenoltl2_project2024_2025"

def connect_to_mysql():
    """
    Establish an SSH tunnel and connect to the MySQL database.
    Returns the MySQL connection and the SSH tunnel.
    """
    try:
        # Start SSH tunnel
        tunnel = sshtunnel.SSHTunnelForwarder(
            (SSH_HOST, 22),
            ssh_username=SSH_USER,
            ssh_password=SSH_PASSWORD,
            remote_bind_address=(MYSQL_HOST, MYSQL_PORT),
            local_bind_address=('127.0.0.1', 3307)
        )

        tunnel.start()

        # Connect to the database
        connection = mysql.connector.connect(
            host='127.0.0.1',  # Localhost after tunnel
            port=3307,
            database=MYSQL_DATABASE,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD
        )

        if connection.is_connected():
            print("Successfully connected to the database")

            # Create a cursor object to execute queries
            cursor = connection.cursor()

            # Example: Fetching the database version
            cursor.execute("SELECT VERSION()")
            version = cursor.fetchone()
            print("Database version:", version[0])

            return connection, tunnel

    except Error as e:
        print("Error while connecting to MySQL:", e)

    finally:
        cursor.close()

def close_db_connection(connection, tunnel):
    """
    Closes the database connection and SSH tunnel.
    """
    if connection:
        connection.close()
    if tunnel:
        tunnel.stop()
    print("Connection closed")

# Connect to MySQL
connection, tunnel = connect_to_mysql()

winUtils.open_login_page(connection)

close_db_connection(connection, tunnel)