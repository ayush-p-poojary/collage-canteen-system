import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

conn = sqlite3.connect('cafeteria.db')


top_items_query = """
SELECT m.item_name, SUM(o.quantity) AS total_orders
FROM orders o
JOIN menu_items m ON o.item_id = m.item_id
GROUP BY m.item_name
ORDER BY total_orders DESC
LIMIT 5;
"""
top_items_df = pd.read_sql_query(top_items_query, conn)

plt.figure(figsize=(6,4))
plt.bar(top_items_df['item_name'], top_items_df['total_orders'], color='skyblue')
plt.title("Top 5 Most Ordered Items")
plt.ylabel("Total Orders")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


ratings_by_hour_query = """
SELECT CAST(SUBSTR(order_time, 1, 2) AS INTEGER) AS hour, 
       ROUND(AVG(rating), 2) AS avg_rating
FROM orders
GROUP BY hour
ORDER BY hour;
"""
ratings_by_hour_df = pd.read_sql_query(ratings_by_hour_query, conn)

plt.figure(figsize=(6,4))
plt.plot(ratings_by_hour_df['hour'], ratings_by_hour_df['avg_rating'], marker='o', color='green')
plt.title("Average Ratings by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Average Rating")
plt.grid(True)
plt.xticks(range(0, 24))
plt.tight_layout()
plt.show()


prep_vs_rating_query = """
SELECT m.prep_time, o.rating
FROM orders o
JOIN menu_items m ON o.item_id = m.item_id;
"""
prep_vs_rating_df = pd.read_sql_query(prep_vs_rating_query, conn)

x = prep_vs_rating_df['prep_time']
y = prep_vs_rating_df['rating']


coeffs = np.polyfit(x, y, 1)
trend_line = np.poly1d(coeffs)

plt.figure(figsize=(6,4))
plt.scatter(x, y, alpha=0.6, color='orange', label='Data points')
plt.plot(x, trend_line(x), color='red', label=f'Trend line: y={coeffs[0]:.2f}x+{coeffs[1]:.2f}')
plt.title("Prep Time vs Rating")
plt.xlabel("Prep Time (mins)")
plt.ylabel("Rating")
plt.legend()
plt.tight_layout()
plt.show()


revenue_by_category_query = """
SELECT m.category, SUM(m.price * o.quantity) AS total_revenue
FROM orders o
JOIN menu_items m ON o.item_id = m.item_id
GROUP BY m.category;
"""
revenue_by_category_df = pd.read_sql_query(revenue_by_category_query, conn)

plt.figure(figsize=(6,6))
plt.pie(revenue_by_category_df['total_revenue'], 
        labels=revenue_by_category_df['category'], 
        autopct='%1.1f%%', 
        startangle=140)
plt.title("Revenue Distribution by Category")
plt.tight_layout()
plt.show()

conn.close()