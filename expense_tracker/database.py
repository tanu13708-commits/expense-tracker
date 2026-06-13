import sqlite3
conn=sqlite3.connect("expense.db")
cursor=conn.cursor()
#create table
cursor.execute('''
               CREATE TABLE IF NOT EXISTS expenses(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    description TEXT,
    date TEXT NOT NULL
)''')
#commit the changes
conn.commit()
conn.close()
print("database and table created successfully")

