import sqlite3
import pandas as pd

conn = sqlite3.connect('cafeteria.db')
df_students = pd.read_sql_query("SELECT * FROM students", conn)
print("\n=== Students Table ===")
print(df_students)

df_menu = pd.read_sql_query("SELECT * FROM menu_items", conn)
print("\n=== Menu Items Table ===")
print(df_menu)

df_orders = pd.read_sql_query("SELECT * FROM orders", conn)
print("\n=== Orders Table ===")
print(df_orders)

conn.close()