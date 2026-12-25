import os
from flask import Flask, render_template, request, flash, redirect, url_for
from flask_wtf.csrf import CSRFProtect
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
app = Flask(__name__)
limiter = Limiter(
    get_remote_address,
    app=app,
    storage_uri="memory://"
)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-only-change-me")
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024
CSRFProtect(app)

def db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST","localhost"),
        port=int(os.getenv("DB_PORT","3306")),
        user=os.getenv("DB_USER","root"),
        password=os.getenv("DB_PASSWORD",""),
        database=os.getenv("DB_NAME","cybersecurity_portfolio"))

@app.get("/")
def home():
    return render_template("index.html")


@app.post("/contact")
@limiter.limit("5 per minute")
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()
    subject = request.form.get("subject", "").strip()

    # Validate required fields
    if not name or not email or not message or "@" not in email:
        flash("Please enter a name, valid email and message.", "error")
        return redirect(url_for("home") + "#contact")

    # Validate field lengths
    if (len(name) > 100 or
        len(email) > 254 or
        len(subject) > 200 or
        len(message) > 3000):
        flash("One or more fields are too long.", "error")
        return redirect(url_for("home") + "#contact")

    conn = cur = None

    try:
        conn = db_connection()
        cur = conn.cursor()

        # Parameterized query prevents SQL injection
        cur.execute(
            "INSERT INTO contact_messages (name, email, subject, message) VALUES (%s, %s, %s, %s)",
            (name, email, subject, message)
        )

        conn.commit()
        flash("Thanks! Your message has been saved.", "success")

    except Error:
        app.logger.exception("Could not save contact form")
        flash("Could not save your message. Please try again later.", "error")

    finally:
        if cur:
            cur.close()
        if conn and conn.is_connected():
            conn.close()

    return redirect(url_for("home") + "#contact")

@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"

    return response

@app.errorhandler(413)
def too_large(_):
    return "Request too large.",413

if __name__=="__main__":
    app.run(host="127.0.0.1",port=5000,debug=os.getenv("FLASK_DEBUG")=="1")
