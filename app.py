"""Flask interface for the Financial Fraud Detection project.

The original report describes a Random Forest model saved as
random_forest_model.joblib. Place that trained model in the project root to
activate live predictions. This repository intentionally does not fabricate
or include a trained model file.
"""
from pathlib import Path
import sqlite3

import joblib
import pandas as pd
from flask import Flask, flash, redirect, render_template, request, url_for
from werkzeug.security import check_password_hash, generate_password_hash

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "users.db"
MODEL_PATH = BASE_DIR / "random_forest_model.joblib"
app = Flask(__name__)
app.secret_key = "change-this-to-a-long-random-secret"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")


@app.route("/")
@app.route("/home")
def home():
    return render_template("home.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not name or not email or len(password) < 8:
            flash("Enter all details. Password must contain at least 8 characters.")
            return render_template("register.html")
        try:
            with get_db() as conn:
                conn.execute("INSERT INTO users(name,email,password_hash) VALUES(?,?,?)",
                             (name, email, generate_password_hash(password)))
            flash("Registration successful. You can now log in.")
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("An account with this email already exists.")
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        with get_db() as conn:
            user = conn.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()
        if user and check_password_hash(user["password_hash"], password):
            flash("Login successful. This demo does not maintain a user session.")
            return redirect(url_for("home"))
        flash("Invalid email or password.")
    return render_template("login.html")


@app.route("/upload", methods=["GET", "POST"])
def upload():
    preview = None
    if request.method == "POST":
        file = request.files.get("file")
        if not file or not file.filename.lower().endswith(".csv"):
            flash("Please select a CSV file.")
        else:
            try:
                df = pd.read_csv(file).head(500)
                preview = df.to_html(classes="table", index=False, border=0)
            except Exception as exc:
                flash(f"Could not read the CSV file: {exc}")
    return render_template("upload.html", table=preview)


@app.route("/model", methods=["GET", "POST"])
def model():
    selected = None
    if request.method == "POST":
        selected = request.form.get("algo")
    algorithms = {
        "1": "Deep Neural Network (DNN)", "2": "Recurrent Neural Network (RNN)",
        "3": "SGD Classifier", "4": "Decision Tree", "5": "Random Forest",
        "6": "XGBoost", "7": "Gradient Boosting", "8": "Federated Random Forest"
    }
    return render_template("model.html", algorithms=algorithms, selected=algorithms.get(selected))


@app.route("/prediction", methods=["GET", "POST"])
def prediction():
    result = None
    if request.method == "POST":
        try:
            values = [float(request.form[k]) for k in
                      ("type", "amount", "oldbalanceOrg", "newbalanceOrig", "oldbalanceDest", "newbalanceDest")]
            if not MODEL_PATH.exists():
                flash("Model file not found. Add random_forest_model.joblib to the project root to enable predictions.")
            else:
                classifier = joblib.load(MODEL_PATH)
                row = pd.DataFrame([values], columns=["type", "amount", "oldbalanceOrg",
                    "newbalanceOrig", "oldbalanceDest", "newbalanceDest"])
                predicted = int(classifier.predict(row)[0])
                result = "Fraud Transaction" if predicted == 1 else "No Fraud Transaction"
        except (ValueError, KeyError) as exc:
            flash(f"Please enter valid numeric values for all fields. {exc}")
        except Exception as exc:
            flash(f"Prediction could not be completed: {exc}")
    return render_template("prediction.html", prediction=result)


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
