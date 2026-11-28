@'
# 🩺 MedTrack — Personal Health Expense Tracker

**MedTrack** is a responsive, full-stack web application designed to centralize, organize, analyze, and export personal and family healthcare expenses. Developed in accordance with **IEEE Std 830 / ISO/IEC/IEEE 29148** software engineering principles, it eliminates the clutter of physical medical receipts and error-prone manual spreadsheets.

🌐 **Live Application:** [https://health-expense-tracker.onrender.com](https://health-expense-tracker.onrender.com)  
*(Note: Hosted on Render's free tier—if the server is asleep, please allow ~30 seconds for the initial cold start.)*

---

## ✨ Key Features

- **🔐 Secure Authentication & Role-Based Access Control (RBAC):** User registration and sign-in protected by salted cryptographic password hashing (`werkzeug.security`), with automatic `admin` role assignment for the first registered account and strict session-scoped data isolation.
- **💳 Complete Expense Management (CRUD):** Record, view, edit (via inline modal), and delete itemized medical expenses across categories (*Doctor Consultation*, *Medicines*, *Laboratory Tests*, *Hospital Charges*, and custom admin-added categories) with server-side validation.
- **📊 Real-Time Financial KPIs & Visual Analytics:** Automated aggregation cards for **Today's Spending**, **This Month**, **This Year**, and **Filtered Total** in Indian Rupees (`₹`), paired with an interactive **Chart.js Doughnut Chart**.
- **🔍 Multi-Criteria Filtering:** Filter expense history dynamically by medical category, custom date ranges (`From Date` – `To Date`), or both with one-click reset.
- **📄 Official Statements & Export (CSV / PDF):** Generate date-bounded Health Expense Statements logged in an audit trail (`reports` table) with one-click **CSV Download** and clean **Print / Save PDF** styling.
- **🛡️ System Administration Panel (`/admin`):** Dedicated admin workspace to add unique medical categories and monitor registered user accounts.

---

## 🏗️ System Architecture

MedTrack follows a **Three-Tier Architecture** separating presentation, business logic, and relational persistence:

- **Presentation Layer:** HTML5, CSS3, Bootstrap 5.3.2, Bootstrap Icons, and Chart.js 4.4.1
- **Application Logic Layer:** Python 3 & Flask Framework (session auth guard, validation, KPI aggregators, RBAC admin controller)
- **Data Persistence Layer:** SQLite 3 (`health_expense.db`) with Foreign Key enforcement across `users`, `categories`, `expenses`, and `reports`

---

## 🛠️ Technology Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend** | Python 3.10+, Flask 3.x, Werkzeug Security |
| **Frontend** | HTML5, CSS3, JavaScript (ES6), Bootstrap 5.3.2, Bootstrap Icons |
| **Data Visualization** | Chart.js 4.4.1 |
| **Database** | SQLite 3 (`health_expense.db` with Foreign Key enforcement) |
| **Deployment** | Gunicorn, Render Cloud (`onrender.com`), Git & GitHub |

---

## 📸 Application Screenshots

| User Registration (`/register`) | Secure Sign In (`/login`) |
| :---: | :---: |
| <img src="screenshots/register.png" width="380" alt="Registration Screen"> | <img src="screenshots/login.png" width="380" alt="Login Screen"> |

| Health Expense Overview (`/dashboard`) | Statements & CSV/PDF Export (`/report`) |
| :---: | :---: |
| <img src="screenshots/dashboard_top.png" width="380" alt="Dashboard Overview"> | <img src="screenshots/report.png" width="380" alt="Expense Statement"> |

---

## 🗄️ Database Schema

The database auto-initializes on first application startup (`init_db()` in `app.py`):

- **`users`**: `user_id (PK)`, `name`, `email (UNIQUE)`, `password_hash`, `role ('user' | 'admin')`
- **`categories`**: `category_id (PK)`, `category_name (UNIQUE)`
- **`expenses`**: `expense_id (PK)`, `user_id (FK)`, `category_id (FK)`, `expense_date`, `amount`, `description`
- **`reports`**: `report_id (PK)`, `user_id (FK)`, `start_date`, `end_date`, `total_amount`, `generated_at`

---

## 💻 Local Setup & Installation

bash
# 1. Clone the repository
git clone https://github.com/SallaSwathi/Health-Expense-Tracker.git
cd Health-Expense-Tracker

# 2. Create and activate a virtual environment
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
python app.py

Open `http://127.0.0.1:5000` in your browser. The first user registered is automatically granted **Administrator** privileges.

---

## 📂 Project Structure

text
Health-Expense-Tracker/
├── app.py                  # Main Flask application, routes, auth, and DB logic
├── schema.sql              # Reference relational database schema
├── requirements.txt        # Python dependencies (Flask, Gunicorn)
├── Procfile                # Render production web server startup command
├── screenshots/            # UI screenshots for documentation
└── templates/              # Jinja2 HTML templates
├── base.html           # Master layout, navbar, and print stylesheet
├── login.html          # User authentication view
├── register.html       # Account creation view
├── dashboard.html      # KPIs, add/edit/delete expense modals & Chart.js
├── report.html         # Date-bounded statements & CSV/PDF export
└── admin.html          # Admin category and user management panel


---

## 👥 Contributors & Supervision

Developed as a **II Year B.Tech – I Semester Software Engineering (Activity Based Learning)** project at **Vasireddy Venkatadri International Technological University (VVITU)**, Department of Computer Science & Engineering (2026–27):

| Roll Number | Team Member |
| :--- | :--- |
| `2025DCSBT10943` | **S. Swetha** |
| `2025DCSBT10944` | **S. Jahnavi** |
| `2025DCSBT10945` | **S. Rani** |
| `2025DCSBT10946` | **S. Swathi** |
| `2025DCSBT10947` | **S. Sathvik** |

**Project Supervisor:** A. Srinivasa Rao, Department of CSE, VVITU
'@ | Out-File -Encoding utf8 README.md