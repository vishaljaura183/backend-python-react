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
                password="mind$123",
                database="python",
                pool_reset_session=True

            )
            
        except Exception as e:
            self.connection = e
    def getConnection(self):
        return self.connection