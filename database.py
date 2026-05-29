import sqlite3 #import python built in sqlite lib ,,lightweight DB 
#stored in single file

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Books Table
cursor.execute(""" 
create table if not exists books(
    id integer primary key autoincrement ,
    title text not null,
    author varchar(20),
    quantity integer not null
    )
""")

# Members Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS members(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
""")

# Issued Books Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS issued_books(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_id INTEGER,
    member_id INTEGER
)
""")

conn.commit()
conn.close()

print("Database created successfully!")