🏥 MedTrack — Personal Health Expense TrackerMedTrack is a responsive, full-stack web application designed to centralize, organize, analyze, and export personal and family healthcare expenses. Developed in accordance with IEEE Std 830 / ISO/IEC/IEEE 29148 software engineering principles, it eliminates the clutter of physical medical receipts and error-prone manual spreadsheets.🌐 Live Application: https://health-expense-tracker.onrender.com(Note: Hosted on Render's free tier—if the server is asleep, please allow ~30 seconds for the initial cold start.)📋 Table of ContentsKey FeaturesSystem ArchitectureTechnology StackProject StructureDatabase SchemaLocal Setup & InstallationCloud Deployment (Render)Application ScreenshotsContributors & Supervision✨ Key Features🔐 Secure Authentication & Role-Based Access Control (RBAC):User registration and sign-in protected by salted cryptographic password hashing (werkzeug.security).Automatic admin role assignment for the first registered account; strict session-scoped tenant isolation ensuring users only access their own records.💳 Complete Expense Management (CRUD):Record, view, edit (via inline modal), and delete itemized medical expenses across categories (Doctor Consultation, Medicines, Laboratory Tests, Hospital Charges, and custom admin-added categories).Server-side input validation enforcing positive monetary values and valid dates.📊 Real-Time Financial KPIs & Visual Analytics:Automated aggregation cards for Today's Spending, This Month, This Year, and Filtered Total in Indian Rupees (₹).Interactive Chart.js Doughnut Chart displaying proportional spending distribution across medical categories.🔍 Multi-Criteria Filtering:Filter expense history dynamically by medical category, custom date ranges (From Date – To Date), or both with one-click reset.📄 Official Statements & Export (CSV / PDF):Generate date-bounded Health Expense Statements logged in an audit trail (reports table).One-click CSV Download for spreadsheet analysis and clean Print / Save as PDF stylesheet for insurance or reimbursement claims.🛡️ System Administration Panel (/admin):Dedicated admin workspace to add new unique medical expense categories and monitor registered user accounts.🏗️ System ArchitectureMedTrack follows a clean Three-Tier Architecture separating presentation, business logic, and relational persistence:┌────────────────────────────────────────────────────────────────────────────┐
│  Users: Regular User / Patient  │  System Administrator (Web Browsers)     │
└─────────────────────────────────────┬──────────────────────────────────────┘
                                      │ HTTPS / HTTP
┌─────────────────────────────────────▼──────────────────────────────────────┐
│  Presentation Layer (HTML5, CSS3, Bootstrap 5.3, Chart.js 4.4)             │
│  Login/Register │ KPI Dashboard │ CRUD Modals │ Doughnut Chart │ CSV/PDF   │
└─────────────────────────────────────┬──────────────────────────────────────┘
                                      │ Jinja2 / Form & Query Requests
┌─────────────────────────────────────▼──────────────────────────────────────┐
│  Application Logic Layer (Python 3 & Flask Framework)                      │
│  Session Guard │ Input Validation │ KPI Aggregator │ RBAC Admin Controller │
└─────────────────────────────────────┬──────────────────────────────────────┘
                                      │ Parameterized SQL (sqlite3)
┌─────────────────────────────────────▼──────────────────────────────────────┐
│  Data Persistence Layer (SQLite 3 - health_expense.db)                     │
│  Tables: users, categories, expenses, reports │ Foreign Key Enforcement    │
└────────────────────────────────────────────────────────────────────────────┘
🛠️ Technology StackLayerTechnologiesBackendPython 3.10+, Flask 3.x, Werkzeug Security, GunicornFrontendHTML5, CSS3, JavaScript (ES6), Bootstrap 5.3.2, Bootstrap Icons 1.11.3Data VisualizationChart.js 4.4.1DatabaseSQLite 3 (health_expense.db) with PRAGMA foreign_keys = ONHosting & CI/CDGitHub + Render Cloud Web Service📁 Project StructureHealth-Expense-Tracker/
├── app.py                  # Core Flask application, routes, auth, CRUD, & CSV export
├── schema.sql              # Reference relational database schema
├── requirements.txt        # Python dependencies (flask, gunicorn)
├── Procfile                # Production WSGI entry point for Render (gunicorn app:app)
├── templates/
│   ├── base.html           # Master layout, navigation bar, flash alerts, & print CSS
│   ├── login.html          # User sign-in view
│   ├── register.html       # New account registration view
│   ├── dashboard.html      # KPI cards, expense entry, Chart.js, filters, & edit modals
│   ├── report.html         # Date-bounded statement, CSV export, & print-PDF layout
│   └── admin.html          # Admin panel for category & user management
└── screenshots/            # UI execution screenshots for documentation
🗄️ Database SchemaThe database auto-initializes on application startup (init_db()) with four normalized tables:users: user_id (PK), name, email (UNIQUE), password_hash, role ('user' | 'admin')categories: category_id (PK), category_name (UNIQUE)expenses: expense_id (PK), user_id (FK → users ON DELETE CASCADE), category_id (FK → categories ON DELETE RESTRICT), expense_date, amount, descriptionreports: report_id (PK), user_id (FK → users ON DELETE CASCADE), start_date, end_date, total_amount, generated_at🚀 Local Setup & InstallationFollow these steps to run MedTrack locally on your machine:Clone the repository:git clone https://github.com/SallaSwathi/Health-Expense-Tracker.git
cd Health-Expense-Tracker
Create and activate a virtual environment:# Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
Install dependencies:pip install -r requirements.txt
Run the Flask development server:python app.py
Open http://127.0.0.1:5000 in your browser. Register your first account to automatically receive Admin privileges.☁️ Cloud Deployment (Render)This repository is pre-configured for zero-downtime deployment on Render:Build Command: pip install -r requirements.txtStart Command: gunicorn app:appLive URL: https://health-expense-tracker.onrender.com📸 Application ScreenshotsRegistration View (/register)Dashboard & Category Chart (/dashboard)Expense Entry & History (/dashboard)Expense Statement & Export (/report)👥 Contributors & SupervisionDeveloped as a Software Engineering Activity Based Learning (ABL) Project at Vasireddy Venkatadri International Technological University (VVITU), Department of Computer Science & Engineering (2026–27):Roll NumberStudent Name2025DCSBT10943S. Swetha2025DCSBT10944S. Jahnavi2025DCSBT10945S. Rani2025DCSBT10946S. Swathi2025DCSBT10947S. SathvikProject Supervisor: A. Srinivasa Rao, Department of Computer Science & Engineering, VVITU.
