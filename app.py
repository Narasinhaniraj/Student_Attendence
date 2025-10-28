from flask import Flask, render_template, request
import sqlite3
from datetime import date

app = Flask(__name__)

# Initialize database
def init_db():
    conn = sqlite3.connect('attendance.db')
    cur = conn.cursor()

    # Create tables if not exist
    cur.execute('''CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    )''')

    cur.execute('''CREATE TABLE IF NOT EXISTS attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        date TEXT,
        status TEXT,
        FOREIGN KEY(student_id) REFERENCES students(id)
    )''')

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    conn = sqlite3.connect('attendance.db')
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    students = cur.fetchall()
    conn.close()
    return render_template('index.html', students=students, today=date.today())

@app.route('/submit', methods=['POST'])
def submit():
    conn = sqlite3.connect('attendance.db')
    cur = conn.cursor()
    today = date.today()
    for key, value in request.form.items():
        cur.execute("INSERT INTO attendance (student_id, date, status) VALUES (?, ?, ?)",
                    (key, today, value))
    conn.commit()
    conn.close()
    return "✅ Attendance submitted successfully! <br><a href='/'>Go Back</a> | <a href='/report'>View Report</a>"

@app.route('/report')
def report():
    conn = sqlite3.connect('attendance.db')
    cur = conn.cursor()
    cur.execute("""
        SELECT s.name,
               SUM(CASE WHEN a.status='Present' THEN 1 ELSE 0 END) AS presents,
               COUNT(a.id) AS total_classes,
               ROUND(SUM(CASE WHEN a.status='Present' THEN 1 ELSE 0 END)*100.0/COUNT(a.id), 2) AS percentage
        FROM students s
        LEFT JOIN attendance a ON s.id = a.student_id
        GROUP BY s.id
    """)
    data = cur.fetchall()
    conn.close()
    return render_template('report.html', data=data)

if __name__ == '__main__':
    app.run(debug=True)
