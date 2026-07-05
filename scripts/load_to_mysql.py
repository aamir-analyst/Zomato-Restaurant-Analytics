import pandas as pd
import mysql.connector

# ===========================
# MySQL Connection
# ===========================

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="analytics"
)

cursor = conn.cursor()

print("Connected to MySQL")

# ===========================
# Load CSV
# ===========================

df = pd.read_csv("data/cleaned/restaurants_cleaned_v2.csv")

print(f"Records Loaded : {len(df)}")

# ===========================
# Create Table
# ===========================

cursor.execute("""
DROP TABLE IF EXISTS zomato;
""")

cursor.execute("""
CREATE TABLE zomato(
    Restaurant TEXT,
    Rating DOUBLE,
    Address TEXT,
    City TEXT,
    Link TEXT
)
""")

# ===========================
# Insert Data
# ===========================

sql = """
INSERT INTO zomato
(Restaurant, Rating, Address, City, Link)
VALUES (%s,%s,%s,%s,%s)
"""

data = list(df.itertuples(index=False, name=None))

cursor.executemany(sql, data)

conn.commit()

print(f"{cursor.rowcount} Records Inserted Successfully.")

cursor.close()
conn.close()

print("Done.")