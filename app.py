from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'eventmanagement_secret_2024'

DB_PATH = os.path.join(os.path.dirname(__file__), 'events.db')

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.executescript('''
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT NOT NULL,
            event_type TEXT NOT NULL,
            event_date TEXT NOT NULL,
            guests_count INTEGER NOT NULL,
            catering INTEGER DEFAULT 0,
            photography INTEGER DEFAULT 0,
            dj_music INTEGER DEFAULT 0,
            catering_type TEXT,
            special_requests TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'Pending'
        );
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT,
            message TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    return render_template('index.html', page='home')

@app.route('/services')
def services():
    return render_template('services.html', page='services')

@app.route('/menu')
def menu():
    return render_template('menu.html', page='menu')

@app.route('/about')
def about():
    return render_template('about.html', page='about')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone', '')
        message = request.form.get('message')
        conn = get_db()
        conn.execute('INSERT INTO contacts (name, email, phone, message) VALUES (?,?,?,?)',
                     (name, email, phone, message))
        conn.commit()
        conn.close()
        flash('Thank you! Your message has been sent successfully.', 'success')
        return redirect(url_for('contact'))
    return render_template('contact.html', page='contact')

@app.route('/book', methods=['GET', 'POST'])
def book():
    if request.method == 'POST':
        customer_name = request.form.get('customer_name')
        phone = request.form.get('phone')
        email = request.form.get('email')
        event_type = request.form.get('event_type')
        event_date = request.form.get('event_date')
        guests_count = request.form.get('guests_count', 0)
        catering = 1 if request.form.get('catering') else 0
        photography = 1 if request.form.get('photography') else 0
        dj_music = 1 if request.form.get('dj_music') else 0
        catering_type = request.form.get('catering_type', '')
        special_requests = request.form.get('special_requests', '')

        conn = get_db()
        conn.execute('''INSERT INTO bookings 
            (customer_name, phone, email, event_type, event_date, guests_count,
             catering, photography, dj_music, catering_type, special_requests)
            VALUES (?,?,?,?,?,?,?,?,?,?,?)''',
            (customer_name, phone, email, event_type, event_date, guests_count,
             catering, photography, dj_music, catering_type, special_requests))
        conn.commit()
        conn.close()
        flash('Booking confirmed! We will contact you shortly.', 'success')
        return redirect(url_for('book'))
    return render_template('book.html', page='book')

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == 'admin' and password == 'admin123':
            session['admin'] = True
            return redirect(url_for('admin_dashboard'))
        flash('Invalid credentials', 'error')
    return render_template('admin_login.html')

@app.route('/admin/dashboard')
def admin_dashboard():
    if not session.get('admin'):
        return redirect(url_for('admin_login'))
    conn = get_db()
    bookings = conn.execute('SELECT * FROM bookings ORDER BY created_at DESC').fetchall()
    contacts = conn.execute('SELECT * FROM contacts ORDER BY created_at DESC').fetchall()
    total = len(bookings)
    pending = sum(1 for b in bookings if b['status'] == 'Pending')
    confirmed = sum(1 for b in bookings if b['status'] == 'Confirmed')
    conn.close()
    return render_template('admin_dashboard.html', bookings=bookings, contacts=contacts,
                           total=total, pending=pending, confirmed=confirmed)

@app.route('/admin/update_status/<int:booking_id>', methods=['POST'])
def update_status(booking_id):
    if not session.get('admin'):
        return jsonify({'error': 'Unauthorized'}), 401
    status = request.form.get('status')
    conn = get_db()
    conn.execute('UPDATE bookings SET status=? WHERE id=?', (status, booking_id))
    conn.commit()
    conn.close()
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/delete/<int:booking_id>', methods=['POST'])
def delete_booking(booking_id):
    if not session.get('admin'):
        return jsonify({'error': 'Unauthorized'}), 401
    conn = get_db()
    conn.execute('DELETE FROM bookings WHERE id=?', (booking_id,))
    conn.commit()
    conn.close()
    flash('Booking deleted.', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin', None)
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
