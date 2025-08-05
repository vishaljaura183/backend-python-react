from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
import mysql.connector
# Async engine (used in your app)

class Mysqldb:

    def __init__(self):

        try:
            self.connection = mysql.connector.connect(
                host="localhost",
                user="python",
                password="Mind#123",
                database="mypython",
                pool_reset_session=True

            )
            # print("----Connected to MySQL database--")   
        except Exception as e:
            self.connection = e
    def getConnection(self):
        return self.connection