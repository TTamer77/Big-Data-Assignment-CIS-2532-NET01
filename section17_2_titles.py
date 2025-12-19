'''
# Chapter 17, Section 17.2
# Displays all records from the titles table using sqlite3
Author: Vincent Orrico
Date: 12/18/2025
'''
import sqlite3

connection = sqlite3.connect('books.db')
cursor = connection.cursor()

cursor.execute("SELECT * FROM titles")

# Column names from metadata
column_names = [col[0] for col in cursor.description]

# Fetch all rows
rows = cursor.fetchall()

# Display table
print(" | ".join(column_names))
print("-" * 60)

for row in rows:
    print(" | ".join(str(item) for item in row))

connection.close()
