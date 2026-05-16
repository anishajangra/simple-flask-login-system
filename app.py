from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"

# Database create
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
email TEXT,
password TEXT
)
""")

conn.commit()
conn.close()


@app.route("/")
def home():
    return render_template("login.html")


@app.route("/signup")
def signup_page():
    return render_template("signup.html")


@app.route("/signup", methods=["POST"])
def signup():

    email = request.form["email"]
    password = request.form["password"]

    conn=sqlite3.connect("users.db")
    cursor=conn.cursor()

    cursor.execute(
    "INSERT INTO users(email,password) VALUES(?,?)",
    (email,password)
    )

    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/login",methods=["POST"])
def login():

    email=request.form["email"]
    password=request.form["password"]

    conn=sqlite3.connect("users.db")
    cursor=conn.cursor()

    cursor.execute(
    "SELECT * FROM users WHERE email=? AND password=?",
    (email,password)
    )

    user=cursor.fetchone()

    if user:

        session["user"]=email

        return redirect("/dashboard")

    return "Wrong Credentials"


@app.route("/dashboard")
def dashboard():

    if "user" in session:

        return render_template(
        "dashboard.html",
        user=session["user"]
        )

    return redirect("/")


@app.route("/logout")
def logout():

    session.pop("user",None)

    return redirect("/")


app.run(debug=True)