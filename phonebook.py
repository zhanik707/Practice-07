import psycopg2
import csv
from config import *

conn = psycopg2.connect(
    host=host,
    database=database,
    user=user,
    password=password,
    port=port
)

cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS phonebook (
        id SERIAL PRIMARY KEY,
        username VARCHAR(100),
        phone VARCHAR(50)
    );
""")
conn.commit()

cur.execute("""
    SELECT table_name 
    FROM information_schema.tables
    WHERE table_schema = 'public' AND table_name = 'phonebook'
""")
print("TABLE CHECK:", cur.fetchall())

while True:
    print("\nPHONEBOOK MENU")
    print("1 - Import from CSV")
    print("2 - Add contact")
    print("3 - Show all contacts")
    print("4 - Search by name")
    print("5 - Update phone")
    print("6 - Delete contact")
    print("7 - Exit")

    choice = input("Choose option: ")

    # IMPORT CSV
    if choice == "1":
        cur.execute("TRUNCATE TABLE phonebook RESTART IDENTITY")
        with open('contacts.csv', 'r') as f:
            reader = csv.reader(f)
            next(reader)

            for row in reader:
                cur.execute(
                    "INSERT INTO phonebook (username, phone) VALUES (%s, %s)",
                    (row[0], row[1])
                )

        conn.commit()
        print("CSV imported!")

    # ADD CONTACT
    elif choice == "2":
        name = input("Enter name: ")
        phone = input("Enter phone: ")

        cur.execute(
            "INSERT INTO phonebook (username, phone) VALUES (%s, %s)",
            (name, phone)
        )

        conn.commit()
        print("Contact added!")

    # SHOW CONTACTS
    elif choice == "3":
        cur.execute("SELECT * FROM phonebook")

        rows = cur.fetchall()

        for row in rows:
            print(row)

    # SEARCH
    elif choice == "4":
        name = input("Search name: ")

        cur.execute(
            "SELECT * FROM phonebook WHERE username=%s",
            (name,)
        )

        rows = cur.fetchall()

        for row in rows:
            print(row)

    # UPDATE
    elif choice == "5":
        name = input("Enter username: ")
        new_phone = input("Enter new phone: ")

        cur.execute(
            "UPDATE phonebook SET phone=%s WHERE username=%s",
            (new_phone, name)
        )

        conn.commit()

        print("Updated!")

    # DELETE
    elif choice == "6":
        name = input("Delete username: ")

        cur.execute(
            "DELETE FROM phonebook WHERE username=%s",
            (name,)
        )

        conn.commit()

        print("Deleted!")

    # EXIT
    elif choice == "7":
        break

    else:
        print("Wrong option!")

cur.close()
conn.close()