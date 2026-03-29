from flask import Flask, render_template, request, redirect, session
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = "secret123"


def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/tours')
def tours():
    return render_template("tours.html")


@app.route('/booking')
def booking():
    return render_template("booking.html")


@app.route('/book', methods=['POST'])
def book():
    name = request.form['name']
    email = request.form['email']
    tour = request.form['tour']
    date = request.form['date']

    if not name or not email or not date:
        return render_template("error.html", message="All fields are required")

    selected_date = datetime.strptime(date, "%Y-%m-%d").date()
    if selected_date < datetime.today().date():
        return render_template("error.html", message="Date cannot be in the past")

    conn = get_db_connection()
    conn.execute(
        "INSERT INTO bookings (name, email, tour, date) VALUES (?, ?, ?, ?)",
        (name, email, tour, date)
    )
    conn.commit()
    conn.close()

    return render_template("success.html", name=name, tour=tour, date=date)


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        if request.form['username'] == 'admin' and request.form['password'] == '1234':
            session['logged_in'] = True
            return redirect('/admin')
        else:
            return render_template("error.html", message="Invalid login")

    return render_template("login.html")


@app.route('/admin')
def admin():
    if not session.get('logged_in'):
        return redirect('/login')

    conn = get_db_connection()
    bookings = conn.execute("SELECT * FROM bookings").fetchall()
    conn.close()

    return render_template("admin.html", bookings=bookings)


if __name__ == '__main__':
    app.run(debug=True)
