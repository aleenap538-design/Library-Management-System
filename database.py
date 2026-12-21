import mysql.connector


def connect_db():
    try:
        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Alna@25072002",
            database="librarry_db"
        )

        
        return con

    except mysql.connector.Error as e:
        print("Database connection failed:", e)
        return None

