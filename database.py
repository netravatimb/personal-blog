from sqlalchemy import create_engine

DATABASE_URL = "oracle+oracledb://USERNAME:PASSWORD@localhost:1521/XE"

engine = create_engine(DATABASE_URL)

def get_db():
    connection = engine.connect()
    try:
        yield connection
    finally:
        connection.close()
