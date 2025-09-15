import sqlite3
import pandas as pd

# Load CSV
df = pd.read_csv('customer_data.csv')

# Connect to SQLite database
conn = sqlite3.connect('churn.db')

# Load data into SQL table
df.to_sql('customers', conn, if_exists='replace', index=False)

print("Database created and data loaded successfully")
conn.close()
