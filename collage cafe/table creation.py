import sqlite3

conn = sqlite3.connect('cafeteria.db')
cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS students 
                  (student_id INTEGER PRIMARY KEY, 
                   name TEXT, 
                   department TEXT, 
                   year INTEGER CHECK(year BETWEEN 1 AND 4), 
                   hostel_resident BOOLEAN)''')

cursor.execute('''CREATE TABLE IF NOT EXISTS menu_items 
                  (item_id INTEGER PRIMARY KEY, 
                   item_name TEXT, 
                   category TEXT, 
                   price REAL, 
                   prep_time INTEGER)''')

cursor.execute('''CREATE TABLE IF NOT EXISTS orders 
                  (order_id INTEGER PRIMARY KEY, 
                   student_id INTEGER, 
                   item_id INTEGER, 
                   order_date TEXT, 
                   order_time TEXT, 
                   quantity INTEGER, 
                   rating INTEGER CHECK(rating BETWEEN 1 AND 5), 
                   wait_time INTEGER)''')

print("Database is created!")
conn.commit()
conn.close()
