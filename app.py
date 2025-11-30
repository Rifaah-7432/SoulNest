from flask import Flask, render_template, request, redirect, session
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "your_secret_key_here"

# -----------------------------
#   MySQL Database Connection
# -----------------------------
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Tottochan@000",
    database="petlist"
)

cursor = db.cursor(dictionary=True)


# -----------------------------
#   ROUTES
# -----------------------------
@app.route("/")
def home():
    return "Welcome to SoulNest!"


# ------------ SIGNUP ----------------
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        confirm = request.form["confirm_password"]

        if password != confirm:
            return "Passwords do not match!"

        # Hash password
        hashed_pw = generate_password_hash(password)

        try:
            cursor.execute(
                "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
                (username, email, hashed_pw)
            )
            db.commit()
            return redirect("/login")

        except mysql.connector.IntegrityError:
            return "Username or email already exists!"

    return render_template("signup.html")


# ------------ LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
        user = cursor.fetchone()

        if user and check_password_hash(user["password"], password):
            session["user"] = user["username"]
            return "Login successful!"
        else:
            return "Invalid username or password!"

    return render_template("login.html")


# ------------ LOGOUT ----------------
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")


# ------------ START SERVER ----------------
if __name__ == "__main__":
    app.run(debug=True)
