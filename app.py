from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
import hashlib
import os
from recommendation import get_career_recommendations

app = Flask(__name__)
app.secret_key = 'career_guidance_secret_key_2024'

DATABASE = 'career_guidance.db'

# ─────────────────────────────────────────────
# DATABASE SETUP
# ─────────────────────────────────────────────

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()

    cursor.executescript('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS assessments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            skills TEXT NOT NULL,
            interests TEXT NOT NULL,
            cgpa REAL NOT NULL,
            submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (student_id) REFERENCES students(id)
        );

        CREATE TABLE IF NOT EXISTS career_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            assessment_id INTEGER NOT NULL,
            career1 TEXT,
            career2 TEXT,
            career3 TEXT,
            FOREIGN KEY (assessment_id) REFERENCES assessments(id)
        );
    ''')
    conn.commit()
    conn.close()

# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def is_logged_in():
    return 'student_id' in session

# ─────────────────────────────────────────────
# ROUTES
# ─────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('index.html', logged_in=is_logged_in(), name=session.get('name', ''))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if is_logged_in():
        return redirect(url_for('assessment'))

    if request.method == 'POST':
        name     = request.form['name'].strip()
        email    = request.form['email'].strip().lower()
        password = request.form['password']
        confirm  = request.form['confirm_password']

        if not name or not email or not password:
            flash('All fields are required.', 'danger')
            return render_template('register.html')

        if password != confirm:
            flash('Passwords do not match.', 'danger')
            return render_template('register.html')

        if len(password) < 6:
            flash('Password must be at least 6 characters.', 'danger')
            return render_template('register.html')

        conn = get_db()
        try:
            conn.execute(
                'INSERT INTO students (name, email, password) VALUES (?, ?, ?)',
                (name, email, hash_password(password))
            )
            conn.commit()
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Email already registered. Please login.', 'warning')
        finally:
            conn.close()

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if is_logged_in():
        return redirect(url_for('assessment'))

    if request.method == 'POST':
        email    = request.form['email'].strip().lower()
        password = request.form['password']

        conn = get_db()
        student = conn.execute(
            'SELECT * FROM students WHERE email = ? AND password = ?',
            (email, hash_password(password))
        ).fetchone()
        conn.close()

        if student:
            session['student_id'] = student['id']
            session['name']       = student['name']
            flash(f"Welcome back, {student['name']}!", 'success')
            return redirect(url_for('assessment'))
        else:
            flash('Invalid email or password.', 'danger')

    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

@app.route('/assessment', methods=['GET', 'POST'])
def assessment():
    if not is_logged_in():
        flash('Please login to take the assessment.', 'warning')
        return redirect(url_for('login'))

    if request.method == 'POST':
        skills    = request.form.getlist('skills')
        interests = request.form.getlist('interests')
        cgpa      = request.form.get('cgpa', '0')

        if not skills or not interests:
            flash('Please select at least one skill and one interest.', 'danger')
            return render_template('assessment.html', name=session['name'])

        try:
            cgpa = float(cgpa)
            if cgpa < 0 or cgpa > 4.0:
                raise ValueError
        except ValueError:
            flash('Please enter a valid CGPA between 0.0 and 4.0.', 'danger')
            return render_template('assessment.html', name=session['name'])

        skills_str    = ','.join(skills)
        interests_str = ','.join(interests)

        conn = get_db()
        cursor = conn.execute(
            'INSERT INTO assessments (student_id, skills, interests, cgpa) VALUES (?, ?, ?, ?)',
            (session['student_id'], skills_str, interests_str, cgpa)
        )
        assessment_id = cursor.lastrowid

        # Get recommendations
        recommendations = get_career_recommendations(skills, interests, cgpa)
        careers = recommendations[:3]
        while len(careers) < 3:
            careers.append('General IT Professional')

        conn.execute(
            'INSERT INTO career_results (assessment_id, career1, career2, career3) VALUES (?, ?, ?, ?)',
            (assessment_id, careers[0], careers[1], careers[2])
        )
        conn.commit()
        conn.close()

        session['last_assessment_id'] = assessment_id
        return redirect(url_for('result'))

    return render_template('assessment.html', name=session['name'])

@app.route('/result')
def result():
    if not is_logged_in():
        return redirect(url_for('login'))

    assessment_id = session.get('last_assessment_id')
    if not assessment_id:
        flash('No assessment found. Please take the assessment first.', 'warning')
        return redirect(url_for('assessment'))

    conn = get_db()
    result_row = conn.execute(
        'SELECT * FROM career_results WHERE assessment_id = ?', (assessment_id,)
    ).fetchone()
    assessment_row = conn.execute(
        'SELECT * FROM assessments WHERE id = ?', (assessment_id,)
    ).fetchone()
    conn.close()

    if not result_row:
        flash('Results not found.', 'danger')
        return redirect(url_for('assessment'))

    careers = [result_row['career1'], result_row['career2'], result_row['career3']]
    skills    = assessment_row['skills'].split(',')
    interests = assessment_row['interests'].split(',')
    cgpa      = assessment_row['cgpa']

    return render_template('result.html',
        name=session['name'],
        careers=careers,
        skills=skills,
        interests=interests,
        cgpa=cgpa
    )

@app.route('/history')
def history():
    if not is_logged_in():
        return redirect(url_for('login'))

    conn = get_db()
    rows = conn.execute('''
        SELECT a.id, a.skills, a.interests, a.cgpa, a.submitted_at,
               r.career1, r.career2, r.career3
        FROM assessments a
        JOIN career_results r ON r.assessment_id = a.id
        WHERE a.student_id = ?
        ORDER BY a.submitted_at DESC
    ''', (session['student_id'],)).fetchall()
    conn.close()

    return render_template('history.html', name=session['name'], rows=rows)

# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

if __name__ == '__main__':
    init_db()
    print("✅ Database initialized.")
    print("🚀 Starting AI Career Guidance System...")
    print("🌐 Open: http://127.0.0.1:5000")
    app.run(debug=True)
