'''
# Exercise 17.1: Books Database
# Author: Vincent Orrico
# Date: 12/19/2025
# Description: This script connects to the books.db database and performs
# the SQL operations requested in the assignment, outputting the results
# directly to the console for documentation.
'''
import sqlite3

# Connect to the database file 'books.db'
# NOTE: Ensure you have the 'books.db' file in the same directory as this script.
connection = sqlite3.connect('books.db')
cursor = connection.cursor()

print("--- SQL and RDBMS Exercises 17.1 ---\n")

# a) Select all authors' last names in descending order
print("a) Authors' last names (descending order):")
cursor.execute("SELECT last FROM authors ORDER BY last DESC")
# Extracting column names properly for printing headers
column_names = [col[0] for col in cursor.description]
print(" | ".join(column_names))
print("-" * 30)
for row in cursor.fetchall():
    print(" | ".join(str(item) for item in row))
print("\n")

# b) Select all book titles in ascending order
print("b) Book titles (ascending order):")
cursor.execute("SELECT title FROM titles ORDER BY title ASC")
column_names = [col[0] for col in cursor.description]
print(" | ".join(column_names))
print("-" * 50)
for row in cursor.fetchall():
    print(" | ".join(str(item) for item in row))
print("\n")

# c) Use an INNER JOIN to select all the books for a specific author.
#    Include the title, copyright year, and ISBN. Order alphabetically by title.
author_last_name_target = "Deitel" # A common author in the sample db
print(f"c) Books by author matching last name '{author_last_name_target}':")
# FIX: Using 'copyright' instead of 'year' and 'a.id' instead of 'a.author_id'
cursor.execute("""
    SELECT t.title, t.copyright, t.ISBN
    FROM titles t
    INNER JOIN author_ISBN a ON t.ISBN = a.ISBN
    INNER JOIN authors au ON a.id = au.id
    WHERE au.last = ?
    ORDER BY t.title ASC
""", (author_last_name_target,))
column_names = [col[0] for col in cursor.description]
print(" | ".join(column_names))
print("-" * 80)
for row in cursor.fetchall():
    print(" | ".join(str(item) for item in row))
print("\n")

# d) Insert a new author into the authors table.
new_author_data = ("John", "Doe")
print(f"d) Attempting to insert new author: {new_author_data[0]} {new_author_data[1]}")
try:
    cursor.execute("INSERT INTO authors (first, last) VALUES (?, ?)", new_author_data)
    connection.commit()
    print(f"   Successfully inserted {new_author_data[1]}.\n")
except sqlite3.IntegrityError:
    print(f"   Author {new_author_data[1]} likely already exists (IntegrityError). Skipping insertion.\n")


# e) Insert a new title for an author.
new_title_data = ("The Future of Python", "2026", "999-9999999999") # title, copyright, ISBN
print(f"e) Attempting to insert new title for {new_author_data[1]}: '{new_title_data[0]}'")

# Get the author's ID we just inserted (or already exists)
author_id_result = cursor.execute("SELECT id FROM authors WHERE last = ? AND first = ?", new_author_data).fetchone()

if author_id_result:
    author_id = author_id_result[0]
    try:
        # FIX: Using 'copyright' instead of 'year'
        cursor.execute("INSERT INTO titles (ISBN, title, copyright) VALUES (?, ?, ?)", 
                       (new_title_data[2], new_title_data[0], new_title_data[1]))
        # FIX: Using 'id' instead of 'author_id'
        cursor.execute("INSERT INTO author_ISBN (id, ISBN) VALUES (?, ?)", 
                       (author_id, new_title_data[2]))
        connection.commit()
        print(f"   Successfully inserted new title and linked to author ID {author_id}.\n")
    except sqlite3.IntegrityError as e:
        print(f"   Error inserting title or ISBN (IntegrityError): {e}\n")
else:
    print(f"   Could not find author ID for {new_author_data[1]}. Cannot insert title data.\n")


# Close connection
connection.close()

print("--- Program Finished ---")