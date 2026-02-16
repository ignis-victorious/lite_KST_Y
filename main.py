#
#  Import LIBRARIES
import sqlite3
from sqlite3 import Connection, Cursor

#  Import FILES
#  ______________________
#


try:
    connection: Connection = sqlite3.connect("./my_db.sql")
    cursor: Cursor = connection.cursor()

    cursor.execute('INSERT INTO DummyData (Name, Age) VALUES ("Buck", 57)')
    connection.commit()

    cursor.execute("SELECT Name, Age FROM DummyData")
    names: list[str | int] = cursor.fetchall()

    for name in names:
        print(f"names: {names}")
except sqlite3.Error as e:
    print(e)
finally:
    connection.close()


# INSERT INTO "main"."DummyData"
# ("ID", "Name", "Age")
# VALUES (4, 'jacob', 27);

# CREATE TABLE "DummyData" (
# 	"ID"	INTEGER NOT NULL,
# 	"Name"	TEXT NOT NULL,
# 	"Age"	INTEGER NOT NULL DEFAULT 25,
# 	PRIMARY KEY("ID")
# );


# def main():
#     print("Hello from lite-kst-y!")


# if __name__ == "__main__":
#     main()
