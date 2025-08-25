import sqlite3
import pandas as pd

# Load the CSV file
csv_path = 'sentiment_master.csv'  # Update if path is different

# Read CSV into DataFrame
df = pd.read_csv(csv_path)

# Connect to SQLite database (it will create a new one if it doesn't exist)
conn = sqlite3.connect('sentiment.db')
cursor = conn.cursor()

# Optional: drop the table if you are re-running the script to start fresh
cursor.execute("DROP TABLE IF EXISTS sentiment")

# Create the sentiment table
cursor.execute('''
    CREATE TABLE sentiment (
        Review TEXT,
        Rating INTEGER,
        Word_Count INTEGER,
        Sentence_Length INTEGER,
        Source TEXT
    )
''')

# Insert data into the table
df.to_sql('sentiment', conn, if_exists='append', index=False)

# Commit and close
conn.commit()
conn.close()

print("Data successfully loaded into SQLite database 'sentiment.db'.")
