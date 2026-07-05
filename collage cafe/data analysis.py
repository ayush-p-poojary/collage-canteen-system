import sqlite3
import pandas as pd


conn = sqlite3.connect('cafeteria.db')


def most_popular_by_category():
    query = """
    SELECT m.category, m.item_name, SUM(o.quantity) AS total_sold
    FROM orders o
    JOIN menu_items m ON o.item_id = m.item_id
    GROUP BY m.category, m.item_name
    HAVING total_sold = (
        SELECT MAX(sub.total_quantity)
        FROM (
            SELECT m2.item_name, m2.category, SUM(o2.quantity) AS total_quantity
            FROM orders o2
            JOIN menu_items m2 ON o2.item_id = m2.item_id
            WHERE m2.category = m.category
            GROUP BY m2.item_name, m2.category
        ) AS sub
        WHERE sub.category = m.category
    )
    ORDER BY m.category;
    """
    return pd.read_sql_query(query, conn)


def avg_satisfaction_by_time():
    query = """
    SELECT 
        CASE
            WHEN CAST(SUBSTR(order_time, 1, 2) AS INTEGER) BETWEEN 5 AND 11 THEN 'Morning'
            WHEN CAST(SUBSTR(order_time, 1, 2) AS INTEGER) BETWEEN 12 AND 16 THEN 'Afternoon'
            WHEN CAST(SUBSTR(order_time, 1, 2) AS INTEGER) BETWEEN 17 AND 21 THEN 'Evening'
            ELSE 'Night'
        END AS time_of_day,
        ROUND(AVG(rating), 2) AS avg_rating
    FROM orders
    GROUP BY time_of_day
    ORDER BY avg_rating DESC;
    """
    return pd.read_sql_query(query, conn)


def department_spending():
    query = """
    SELECT s.department, ROUND(SUM(m.price * o.quantity), 2) AS total_spent
    FROM orders o
    JOIN students s ON o.student_id = s.student_id
    JOIN menu_items m ON o.item_id = m.item_id
    GROUP BY s.department
    ORDER BY total_spent DESC;
    """
    return pd.read_sql_query(query, conn)


def prep_time_vs_rating():
    query = """
    SELECT m.item_name, m.prep_time, ROUND(AVG(o.rating), 2) AS avg_rating
    FROM orders o
    JOIN menu_items m ON o.item_id = m.item_id
    GROUP BY m.item_name, m.prep_time
    ORDER BY m.prep_time DESC;
    """
    return pd.read_sql_query(query, conn)


def wait_vs_prep_time():
    query = """
    SELECT m.item_name, m.prep_time, ROUND(AVG(o.wait_time), 2) AS avg_wait_time,
           ROUND(AVG(o.wait_time) - m.prep_time, 2) AS delay
    FROM orders o
    JOIN menu_items m ON o.item_id = m.item_id
    GROUP BY m.item_name, m.prep_time
    ORDER BY delay DESC;
    """
    return pd.read_sql_query(query, conn)

print("\n1. Most popular by category:\n", most_popular_by_category())
print("\n2. Avg satisfaction by time:\n", avg_satisfaction_by_time())
print("\n3. Dept spending:\n", department_spending())
print("\n4. Prep time vs rating:\n", prep_time_vs_rating())
print("\n5. Wait vs prep time:\n", wait_vs_prep_time())

conn.close()