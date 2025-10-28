import sqlite3

# Connect to the existing database
conn = sqlite3.connect('attendance.db')
cur = conn.cursor()

# Add sample student names (you can modify them)
students = ['Narasimha Rao', 'Ravi Kumar', 'Sita Devi', 'Manoj Reddy', 'Lakshmi Priya']

for s in students:
    cur.execute("INSERT INTO students (name) VALUES (?)", (s,))

conn.commit()
conn.close()

print("✅ Students added successfully!")
