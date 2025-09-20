# Flask main app file (Email verification skipped)
from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import difflib
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash
from math_solver import solve_math  # Import math solver
import requests

app = Flask(__name__)
app.secret_key = "your_secret_key"

# Database connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="chatbot_db"
)
cursor = db.cursor(dictionary=True)

# Default values
DEFAULT_LANG = "english"
TABLE_MAP = {
    "english": "english_bot",
    "hindi": "hindi_bot",
    "gujarati": "gujarati_bot",
    "hinglish": "hinglish_bot"
}

# ---------------- ML preparation ----------------
vectorizers = {}
question_vectors = {}
answers_map = {}

def prepare_ml(language):
    table_name = TABLE_MAP.get(language, TABLE_MAP["english"])
    cursor.execute(f"SELECT user_input, bot_response FROM {table_name}")
    rows = cursor.fetchall()
    if not rows:
        return
    questions = [row['user_input'].lower() for row in rows]
    answers = [row['bot_response'] for row in rows]
    vec = TfidfVectorizer()
    q_vec = vec.fit_transform(questions)
    vectorizers[language] = vec
    question_vectors[language] = q_vec
    answers_map[language] = answers

for lang in TABLE_MAP.keys():
    prepare_ml(lang)

# ---------------- Fallback functions ----------------
def find_best_match(message, responses):
    matches = difflib.get_close_matches(message, responses.keys(), n=1, cutoff=0.5)
    if matches:
        return responses[matches[0]]
    return None

def ml_fallback(message, language):
    if language not in vectorizers:
        return None
    vec = vectorizers[language]
    q_vec = question_vectors[language]
    ans_list = answers_map[language]
    msg_vec = vec.transform([message])
    sim = cosine_similarity(msg_vec, q_vec)
    idx = sim.argmax()
    if sim[0][idx] > 0.4:
        return ans_list[idx]
    return None

# ---------------- Flask routes ----------------
@app.route("/")
def home():
    return render_template(
        "EduGenius.html",
        user_name=session.get("user_name", "Guest"),
        user_photo=session.get("user_photo", "default.png")
    )

@app.route("/assistant")
def chat_page():
    if "user_name" not in session:
        session["user_name"] = "Guest"
    if "language" not in session:
        session["language"] = DEFAULT_LANG
    if "chat_history" not in session:
        session["chat_history"] = []
    return render_template("assistant.html", user_name=session.get("user_name"))

# ---------------- Login ----------------
# ---------------- Login (using username) ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("name")
        password = request.form.get("password")

        if not username or not password:
            flash("⚠️ Please enter both username and password.", "warning")
            return redirect(url_for("login"))

        # Check if user exists by username
        cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
        user = cursor.fetchone()

        if user:
            # ✅ Check password
            if check_password_hash(user["password"], password):
                session["user_id"] = user["id"]
                session["user_name"] = user["username"]
                session["user_photo"] = user["photo"] if user.get("photo") else user["username"][0].upper()
                flash(f"✅ Welcome {user['username']}!", "success")
                return redirect(url_for("home"))
            else:
                flash("❌ Wrong password, please try again.", "danger")
        else:
            flash("❌ Username does not exist. Please sign up first.", "danger")

    return render_template("login.html")

# ---------------- Logout ----------------
@app.route("/logout")
def logout():
    session.clear()  # Clears all session data
    flash("✅ You have been logged out.", "success")
    return redirect(url_for("home"))


# ---------------- Signup (Email verification skipped) ----------------
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")

        if not name or not email or not password or not confirm_password:
            flash("⚠️ Please fill in all fields.", "warning")
            return redirect(url_for("signup"))

        if password != confirm_password:
            flash("❌ Passwords do not match.", "danger")
            return redirect(url_for("signup"))

        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        existing_user = cursor.fetchone()
        if existing_user:
            flash("⚠️ Email already registered. Please login.", "warning")
            return redirect(url_for("login"))

        hashed_password = generate_password_hash(password)

        try:
            # ✅ Directly mark as verified
            cursor.execute(
                "INSERT INTO users (username, email, password, photo, is_verified) VALUES (%s, %s, %s, %s, %s)",
                (name, email, hashed_password, "default.png", 1)
            )
            db.commit()
            flash("🎉 Account created! You can now login.", "success")
            return redirect(url_for("login"))

        except Exception as e:
            db.rollback()
            flash(f"❌ Error creating account: {str(e)}", "danger")
            return redirect(url_for("signup"))

    return render_template("signup.html")

# ---------------- Chatbot ----------------
@app.route("/chat_message", methods=["POST"])
def chat_message():
    data = request.get_json()
    message = data.get("message", "").strip()
    history = session.get("chat_history", [])
    language = session.get("language", DEFAULT_LANG)
    user_name = session.get("user_name", "Friend")

    reply = None

    if message.lower().startswith("my name is "):
        user_name = message[11:].strip().capitalize()
        session["user_name"] = user_name
        reply = f"Nice to meet you, {user_name}! 😊"
    elif message.lower().startswith("mera naam "):
        user_name = message[10:].replace("hai", "").strip().capitalize()
        session["user_name"] = user_name
        reply = f"आपसे मिलकर अच्छा लगा, {user_name}! 😊"
    elif message.lower().startswith("maru naam "):
        user_name = message[10:].replace("che", "").strip().capitalize()
        session["user_name"] = user_name
        reply = f"તમને મળી ને આનંદ થયો, {user_name}! 😊"
    else:
        msg_lower = message.lower()

        if "hindi" in msg_lower:
            session["language"] = "hindi"
            reply = "ठीक है! अब मैं हिंदी में बात करूंगा।"
        elif "gujarati" in msg_lower:
            session["language"] = "gujarati"
            reply = "બરાબર! હવે હું ગુજરાતી માં વાત કરીશ."
        elif "english" in msg_lower:
            session["language"] = "english"
            reply = "Okay! I will speak in English now."
        elif "hinglish" in msg_lower:
            session["language"] = "hinglish"
            reply = "Okay! Ab main Hinglish me baat karunga 😎"
        else:
            try:
                reply = solve_math(message)
                if "Sorry" in reply or "Error" in reply:
                    reply = None
            except Exception:
                reply = None

            if not reply:
                table_name = TABLE_MAP.get(language, TABLE_MAP["english"])
                cursor.execute(f"SELECT user_input, bot_response FROM {table_name}")
                rows = cursor.fetchall()
                responses = {row['user_input'].lower(): row['bot_response'] for row in rows}

                reply = responses.get(message.lower())
                if not reply:
                    reply = find_best_match(message.lower(), responses)
                if not reply:
                    reply = ml_fallback(message.lower(), language)
                if not reply:
                    reply = "Sorry, I didn't understand that. Can you rephrase?"

    if reply and "{name}" in reply:
        reply = reply.replace("{name}", session.get("user_name", "Friend"))

    history.append({"role": "user", "message": message})
    history.append({"role": "assistant", "message": reply})
    session["chat_history"] = history[-10:]

    return jsonify({"reply": reply, "history": session["chat_history"]})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
