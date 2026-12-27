import mysql.connector

class DbConnection:
    def connect(self):
        dbcon = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="AnalyticsDB"
        )

        if dbcon.is_connected():
            print("Successfully connected to MYSQL")

        return dbcon