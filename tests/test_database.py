
from sqlalchemy import text
from database.database import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT VERSION()"))
        print("MariaDB connected successfully!")
        print("Version:", result.scalar())

except Exception as error:
    print("Database connection failed:", error)
