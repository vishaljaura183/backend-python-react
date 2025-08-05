# server/models.py
from sqlalchemy import Column, Integer, String, Text
# from  server.database.database import Base
# from ..database.database import Mysqldb
from database.database import Mysqldb


class CreateSchema:

    mycon = Mysqldb()

    def __init__(self):
        self.mycon = Mysqldb()

    def CreateTables(self):
        # pass
        cursor = self.mycon.connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS blogs (
                id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(255),
                content TEXT
            )
        """)

    #     cursor.execute("""
    #         CREATE TABLE IF NOT EXISTS users (
    #             id INT AUTO_INCREMENT PRIMARY KEY,
    #             name VARCHAR(255),
    #             description TEXT
    #         )
    #     """)
    
