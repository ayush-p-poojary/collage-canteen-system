import sqlite3
import pandas as pd

conn = sqlite3.connect('cafeteria.db')


total_revenue = pd.read_sql_query("""
SELECT ROUND(SUM(m.price * o.quantity), 2) AS revenue
FROM orders o
JOIN menu_items m ON o.item_id = m.item_id;
""", conn)['revenue'][0]


most_profitable_item = pd.read_sql_query("""
SELECT m.item_name, ROUND(SUM(m.price * o.quantity), 2) AS item_revenue
FROM orders o
JOIN menu_items m ON o.item_id = m.item_id
GROUP BY m.item_name
ORDER BY item_revenue DESC
LIMIT 1;
""", conn).iloc[0]


most_profitable_category = pd.read_sql_query("""
SELECT m.category, ROUND(SUM(m.price * o.quantity), 2) AS category_revenue
FROM orders o
JOIN menu_items m ON o.item_id = m.item_id
GROUP BY m.category
ORDER BY category_revenue DESC
LIMIT 1;
""", conn).iloc[0]


peak_hours = pd.read_sql_query("""
SELECT CAST(SUBSTR(order_time, 1, 2) AS INTEGER) AS hour, COUNT(*) AS total_orders
FROM orders
GROUP BY hour
ORDER BY total_orders DESC
LIMIT 3;
""", conn)


avg_satisfaction = pd.read_sql_query("""
SELECT ROUND(AVG(rating), 2) AS avg_rating
FROM orders;
""", conn)['avg_rating'][0]

conn.close()


report = f"""
Cafeteria Weekly Report
-----------------------------------
Total Revenue: Rs {total_revenue}

Most Profitable Item: {most_profitable_item['item_name']} (Rs {most_profitable_item['item_revenue']})
Most Profitable Category: {most_profitable_category['category']} (Rs {most_profitable_category['category_revenue']})

Peak Ordering Hours:
{', '.join(f"{row['hour']}:00" for _, row in peak_hours.iterrows())}

Average Customer Satisfaction: {avg_satisfaction}/5

Recommendations:
1. Increase availability of {most_profitable_item['item_name']} during peak hours.
2. Offer quick-service options in the {most_profitable_category['category']} category to maximize sales.
3. Add promotions or combos during {peak_hours.iloc[0]['hour']}:00-{(peak_hours.iloc[0]['hour']+1)%24}:00 to leverage demand.

-----------------------------------
"""

print(report)