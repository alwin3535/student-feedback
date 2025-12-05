from flask import Flask, render_template, request, redirect, session
import mysql.connector
import os
app = Flask(__name__)
app.secret_key = "secret123"

# ✅ CHANGE PASSWORD IF YOU HAVE ONE


db = mysql.connector.connect(
    host=os.environ.get("DB_HOST"),
    user=os.environ.get("DB_USER"),
    password=os.environ.get("DB_PASSWORD"),
    database=os.environ.get("DB_NAME")
)


cursor = db.cursor()

# ---------------- HOME ----------------
@app.route('/')
def index():
    return render_template("index.html")

# ---------------- SUBMIT FEEDBACK ----------------
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    message = request.form['message']

    cursor.execute(
        "INSERT INTO feedback (name, email, message) VALUES (%s, %s, %s)",
        (name, email, message)
    )
    db.commit()

    return "Success"

# ---------------- LOGIN ----------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        username = request.form['username']
        password = request.form['password']

        cursor.execute(
            "SELECT * FROM admin WHERE username=%s AND password=%s",
            (username, password)
        )
        admin = cursor.fetchone()

        if admin:
            session['admin'] = username
            return redirect('/admin')
        else:
            return "Invalid Login"

    return render_template("login.html")

# ---------------- ADMIN DASHBOARD ----------------
@app.route('/admin')
def admin():
    if 'admin' not in session:
        return redirect('/login')

    cursor.execute("SELECT * FROM feedback ORDER BY id DESC")
    data = cursor.fetchall()

    return render_template("admin.html", feedbacks=data)

# ---------------- DELETE ----------------
@app.route('/delete/<int:id>')
def delete(id):
    if 'admin' not in session:
        return redirect('/login')

    cursor.execute("DELETE FROM feedback WHERE id=%s", (id,))
    db.commit()

    return redirect('/admin')

# ---------------- LOGOUT ----------------
@app.route('/logout')
def logout():
    session.pop('admin', None)
    return redirect('/login')

if __name__ == "__main__":
    app.run(debug=True)
