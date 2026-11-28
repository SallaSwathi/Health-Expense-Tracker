import csv
import io
import sqlite3
from datetime import date
from flask import Flask, render_template, request, redirect, url_for, session, flash, Response
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "health_tracker_secret_key_2026"
DB_NAME = "health_expense.db"

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT DEFAULT 'user'
        );

        CREATE TABLE IF NOT EXISTS categories (
            category_id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_name TEXT UNIQUE NOT NULL
        );

        CREATE TABLE IF NOT EXISTS expenses (
            expense_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            category_id INTEGER NOT NULL,
            expense_date TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT,
            FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
            FOREIGN KEY (category_id) REFERENCES categories(category_id) ON DELETE RESTRICT
        );

        CREATE TABLE IF NOT EXISTS reports (
            report_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            start_date TEXT NOT NULL,
            end_date TEXT NOT NULL,
            total_amount REAL NOT NULL,
            generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
        );
    """)
    for cat in ['Doctor Consultation', 'Medicines', 'Laboratory Tests', 'Hospital Charges']:
        cur.execute("INSERT OR IGNORE INTO categories (category_name) VALUES (?)", (cat,))
    conn.commit()
    conn.close()

init_db()

# --- 1. AUTHENTICATION & REGISTRATION ---
@app.route("/", methods=["GET", "POST"])
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        conn = get_db()
        user = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        conn.close()

        if user and check_password_hash(user["password_hash"], password):
            session["user_id"] = user["user_id"]
            session["user_name"] = user["name"]
            session["role"] = user["role"]
            return redirect(url_for("dashboard"))
        flash("Invalid email or password.", "danger")
    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        if not name or not email or not password:
            flash("All fields are required.", "danger")
            return redirect(url_for("register"))

        conn = get_db()
        try:
            user_count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
            role = "admin" if user_count == 0 else "user"
            conn.execute(
                "INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)",
                (name, email, generate_password_hash(password), role)
            )
            conn.commit()
            flash(f"Registration successful ({role})! Please log in.", "success")
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("Email already registered.", "danger")
        finally:
            conn.close()
    return render_template("register.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# --- 2. DASHBOARD: VIEW, FILTER & CALCULATIONS ---
@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))

    uid = session["user_id"]
    cat_id = request.args.get("category_id", "")
    start_date = request.args.get("start_date", "")
    end_date = request.args.get("end_date", "")

    conn = get_db()
    today = date.today()
    today_str = today.strftime("%Y-%m-%d")
    month_str = today.strftime("%Y-%m")
    year_str = today.strftime("%Y")

    daily_total = conn.execute(
        "SELECT COALESCE(SUM(amount), 0) FROM expenses WHERE user_id=? AND expense_date=?",
        (uid, today_str)
    ).fetchone()[0]

    monthly_total = conn.execute(
        "SELECT COALESCE(SUM(amount), 0) FROM expenses WHERE user_id=? AND strftime('%Y-%m', expense_date)=?",
        (uid, month_str)
    ).fetchone()[0]

    yearly_total = conn.execute(
        "SELECT COALESCE(SUM(amount), 0) FROM expenses WHERE user_id=? AND strftime('%Y', expense_date)=?",
        (uid, year_str)
    ).fetchone()[0]

    query = """
        SELECT e.*, c.category_name FROM expenses e
        JOIN categories c ON e.category_id = c.category_id
        WHERE e.user_id = ?
    """
    params = [uid]
    if cat_id:
        query += " AND e.category_id = ?"
        params.append(cat_id)
    if start_date and end_date:
        query += " AND e.expense_date BETWEEN ? AND ?"
        params.extend([start_date, end_date])
    query += " ORDER BY e.expense_date DESC"

    expenses = conn.execute(query, tuple(params)).fetchall()
    filtered_total = round(sum(e["amount"] for e in expenses), 2)
    categories = conn.execute("SELECT * FROM categories").fetchall()
    conn.close()

    return render_template(
        "dashboard.html",
        expenses=expenses, categories=categories,
        daily_total=round(daily_total, 2), monthly_total=round(monthly_total, 2),
        yearly_total=round(yearly_total, 2), filtered_total=filtered_total,
        cat_id=cat_id, start_date=start_date, end_date=end_date
    )

# --- 3. ADD, EDIT & DELETE EXPENSE ---
@app.route("/add_expense", methods=["POST"])
def add_expense():
    if "user_id" not in session:
        return redirect(url_for("login"))

    exp_date = request.form.get("expense_date")
    cat_id = request.form.get("category_id")
    amount = request.form.get("amount")
    desc = request.form.get("description", "").strip()

    try:
        if not exp_date or not cat_id or float(amount) <= 0:
            raise ValueError
    except (ValueError, TypeError):
        flash("Please enter a valid date, category, and amount greater than 0.", "danger")
        return redirect(url_for("dashboard"))

    conn = get_db()
    conn.execute(
        "INSERT INTO expenses (user_id, category_id, expense_date, amount, description) VALUES (?, ?, ?, ?, ?)",
        (session["user_id"], cat_id, exp_date, float(amount), desc)
    )
    conn.commit()
    conn.close()
    flash("Expense added successfully!", "success")
    return redirect(url_for("dashboard"))

@app.route("/edit_expense/<int:expense_id>", methods=["POST"])
def edit_expense(expense_id):
    if "user_id" not in session:
        return redirect(url_for("login"))

    exp_date = request.form.get("expense_date")
    cat_id = request.form.get("category_id")
    amount = request.form.get("amount")
    desc = request.form.get("description", "").strip()

    conn = get_db()
    conn.execute(
        "UPDATE expenses SET expense_date=?, category_id=?, amount=?, description=? WHERE expense_id=? AND user_id=?",
        (exp_date, cat_id, float(amount), desc, expense_id, session["user_id"])
    )
    conn.commit()
    conn.close()
    flash("Expense updated!", "success")
    return redirect(url_for("dashboard"))

@app.route("/delete_expense/<int:expense_id>", methods=["POST"])
def delete_expense(expense_id):
    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()
    conn.execute("DELETE FROM expenses WHERE expense_id=? AND user_id=?", (expense_id, session["user_id"]))
    conn.commit()
    conn.close()
    flash("Expense deleted.", "warning")
    return redirect(url_for("dashboard"))

# --- 4. REPORT GENERATION (VIEW & CSV DOWNLOAD) ---
@app.route("/report")
def report():
    if "user_id" not in session:
        return redirect(url_for("login"))

    uid = session["user_id"]
    start_date = request.args.get("start_date", str(date.today().replace(day=1)))
    end_date = request.args.get("end_date", str(date.today()))

    conn = get_db()
    records = conn.execute("""
        SELECT e.expense_date, c.category_name, e.amount, e.description
        FROM expenses e JOIN categories c ON e.category_id = c.category_id
        WHERE e.user_id=? AND e.expense_date BETWEEN ? AND ?
        ORDER BY e.expense_date ASC
    """, (uid, start_date, end_date)).fetchall()
    total = round(sum(r["amount"] for r in records), 2)

    conn.execute(
        "INSERT INTO reports (user_id, start_date, end_date, total_amount) VALUES (?, ?, ?, ?)",
        (uid, start_date, end_date, total)
    )
    conn.commit()
    conn.close()

    if request.args.get("download") == "csv":
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["Date", "Category", "Description", "Amount (INR)"])
        for r in records:
            writer.writerow([r["expense_date"], r["category_name"], r["description"], r["amount"]])
        writer.writerow(["", "", "TOTAL", total])
        return Response(
            output.getvalue(),
            mimetype="text/csv",
            headers={"Content-Disposition": f"attachment;filename=health_report_{start_date}_to_{end_date}.csv"}
        )

    return render_template("report.html", records=records, total=total, start_date=start_date, end_date=end_date)

# --- 5. ADMIN PANEL (USERS & CATEGORIES) ---
@app.route("/admin", methods=["GET", "POST"])
def admin():
    if session.get("role") != "admin":
        flash("Access denied. Admin privileges required.", "danger")
        return redirect(url_for("dashboard"))

    conn = get_db()
    if request.method == "POST":
        new_cat = request.form.get("category_name", "").strip()
        if new_cat:
            try:
                conn.execute("INSERT INTO categories (category_name) VALUES (?)", (new_cat,))
                conn.commit()
                flash("Category added.", "success")
            except sqlite3.IntegrityError:
                flash("Category already exists.", "danger")

    users = conn.execute("SELECT user_id, name, email, role FROM users").fetchall()
    categories = conn.execute("SELECT * FROM categories").fetchall()
    conn.close()
    return render_template("admin.html", users=users, categories=categories)

if __name__ == "__main__":
    app.run(debug=True)