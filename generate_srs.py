import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

# ==========================================
# 1. DIAGRAM GENERATORS (300 DPI PNGs)
# ==========================================

def draw_use_case_diagram(filename="use_case_diagram.png"):
    fig, ax = plt.subplots(figsize=(10, 6.2), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6.2)
    ax.axis("off")

    # System Boundary
    boundary = patches.FancyBboxPatch((2.3, 0.4), 5.4, 5.4, boxstyle="round,pad=0.1",
                                      linewidth=2, edgecolor="#0f766e", facecolor="#f0fdfa")
    ax.add_patch(boundary)
    ax.text(5.0, 5.55, "MedTrack: Health Expense Tracker System", ha="center", va="center",
            fontsize=11, fontweight="bold", color="#0f766e")

    def draw_actor(x, y, label):
        ax.add_patch(plt.Circle((x, y + 0.55), 0.22, fill=False, lw=2, edgecolor="#1e293b"))
        ax.plot([x, x], [y + 0.33, y - 0.15], color="#1e293b", lw=2)
        ax.plot([x - 0.3, x + 0.3], [y + 0.15, y + 0.15], color="#1e293b", lw=2)
        ax.plot([x, x - 0.25], [y - 0.15, y - 0.55], color="#1e293b", lw=2)
        ax.plot([x, x + 0.25], [y - 0.15, y - 0.55], color="#1e293b", lw=2)
        ax.text(x, y - 0.8, label, ha="center", va="center", fontsize=10, fontweight="bold", color="#1e293b")

    draw_actor(1.0, 3.2, "Regular User")
    draw_actor(9.0, 3.2, "System Admin")

    use_cases = [
        (5.0, 4.95, "Register / Login / Logout"),
        (5.0, 4.25, "Add Health Expense"),
        (5.0, 3.55, "View, Edit & Delete Expenses"),
        (5.0, 2.85, "Filter & View Spending Charts"),
        (5.0, 2.15, "Generate & Export CSV/PDF Report"),
        (5.0, 1.45, "Manage Expense Categories"),
        (5.0, 0.80, "View Registered Users")
    ]

    uc_centers = {}
    for idx, (cx, cy, text) in enumerate(use_cases):
        ellipse = patches.Ellipse((cx, cy), width=3.9, height=0.52,
                                  edgecolor="#0d9488", facecolor="#ffffff", lw=1.5)
        ax.add_patch(ellipse)
        ax.text(cx, cy, text, ha="center", va="center", fontsize=8.8, color="#0f172a", fontweight="medium")
        uc_centers[idx] = (cx, cy)

    # Regular User links (0 to 4)
    for idx in range(5):
        cx, cy = uc_centers[idx]
        ax.plot([1.35, cx - 1.95], [3.3, cy], color="#475569", lw=1.2)

    # Admin links (0, 5, 6)
    for idx in [0, 5, 6]:
        cx, cy = uc_centers[idx]
        ax.plot([8.65, cx + 1.95], [3.3, cy], color="#0f766e", lw=1.2, linestyle="--")

    plt.tight_layout()
    plt.savefig(filename, dpi=300)
    plt.close()


def draw_class_diagram(filename="class_diagram.png"):
    fig, ax = plt.subplots(figsize=(10.5, 6.2), dpi=300)
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 6.2)
    ax.axis("off")

    def draw_uml_class(x, y, w, h, title, attrs, methods, header_color="#0f766e"):
        # Outer box
        ax.add_patch(patches.Rectangle((x, y), w, h, lw=1.6, edgecolor="#1e293b", facecolor="#ffffff"))
        # Header
        hh = 0.42
        ax.add_patch(patches.Rectangle((x, y + h - hh), w, hh, lw=1.6, edgecolor="#1e293b", facecolor=header_color))
        ax.text(x + w / 2, y + h - hh / 2, title, ha="center", va="center", color="white", fontsize=9.5, fontweight="bold")
        # Divider between attributes and methods
        split_y = y + h * 0.42
        ax.plot([x, x + w], [split_y, split_y], color="#1e293b", lw=1.2)
        ax.text(x + 0.12, y + h - hh - 0.14, "\n".join(attrs), ha="left", va="top", fontsize=7.8, family="monospace", color="#0f172a")
        ax.text(x + 0.12, split_y - 0.12, "\n".join(methods), ha="left", va="top", fontsize=7.8, family="monospace", color="#334155")

    # User Class
    draw_uml_class(0.3, 3.3, 3.0, 2.5, "User",
                   ["+ user_id: int (PK)", "+ name: str", "+ email: str", "- password_hash: str", "+ role: str"],
                   ["+ register()", "+ login()", "+ logout()"])

    # Expense Class
    draw_uml_class(4.0, 3.1, 3.1, 2.7, "Expense",
                   ["+ expense_id: int (PK)", "+ user_id: int (FK)", "+ category_id: int (FK)", "+ expense_date: date", "+ amount: float", "+ description: str"],
                   ["+ add_expense()", "+ edit_expense()", "+ delete_expense()", "+ filter_expenses()"])

    # Category Class
    draw_uml_class(7.6, 3.5, 2.6, 2.2, "Category",
                   ["+ category_id: int (PK)", "+ category_name: str"],
                   ["+ add_category()", "+ get_all()"])

    # Report Class
    draw_uml_class(4.0, 0.3, 3.1, 2.1, "Report",
                   ["+ report_id: int (PK)", "+ user_id: int (FK)", "+ start_date: date", "+ end_date: date", "+ total_amount: float"],
                   ["+ generate_summary()", "+ export_csv()"])

    # Relationships
    ax.plot([3.3, 4.0], [4.55, 4.55], color="#1e293b", lw=1.5)
    ax.text(3.4, 4.68, "1", fontsize=8.5, fontweight="bold")
    ax.text(3.75, 4.68, "0..*", fontsize=8.5, fontweight="bold")

    ax.plot([7.1, 7.6], [4.55, 4.55], color="#1e293b", lw=1.5)
    ax.text(7.15, 4.68, "0..*", fontsize=8.5, fontweight="bold")
    ax.text(7.45, 4.68, "1", fontsize=8.5, fontweight="bold")

    ax.plot([1.8, 1.8, 4.0], [3.3, 1.35, 1.35], color="#1e293b", lw=1.5)
    ax.text(1.9, 3.05, "1", fontsize=8.5, fontweight="bold")
    ax.text(3.65, 1.48, "0..*", fontsize=8.5, fontweight="bold")

    plt.tight_layout()
    plt.savefig(filename, dpi=300)
    plt.close()


def draw_flowchart(filename="system_flowchart.png"):
    fig, ax = plt.subplots(figsize=(8.5, 7.2), dpi=300)
    ax.set_xlim(0, 8.5)
    ax.set_ylim(0, 7.2)
    ax.axis("off")

    def box(x, y, w, h, text, shape="rect", color="#e0f2fe", edge="#0284c7"):
        if shape == "oval":
            p = patches.FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0.15,rounding_size=0.3",
                                       fc=color, ec=edge, lw=1.6)
            ax.add_patch(p)
        elif shape == "diamond":
            pts = [[x, y + h/2], [x + w/2, y], [x, y - h/2], [x - w/2, y]]
            ax.add_patch(patches.Polygon(pts, closed=True, fc="#fef3c7", ec="#d97706", lw=1.6))
        else:
            p = patches.FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0.05",
                                       fc=color, ec=edge, lw=1.6)
            ax.add_patch(p)
        ax.text(x, y, text, ha="center", va="center", fontsize=8.5, fontweight="bold", color="#0f172a")

    def arrow(x1, y1, x2, y2, label=""):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="->", lw=1.5, color="#334155"))
        if label:
            ax.text((x1 + x2)/2 + 0.15, (y1 + y2)/2, label, fontsize=8, fontweight="bold", color="#b45309")

    box(4.25, 6.7, 2.2, 0.42, "Start Application", shape="oval", color="#ccfbf1", edge="#0f766e")
    box(4.25, 5.8, 2.8, 0.48, "User Login / Registration")
    box(4.25, 4.7, 2.6, 0.85, "Valid Credentials?", shape="diamond")
    box(1.4, 4.7, 2.0, 0.48, "Display Error Alert", color="#fee2e2", edge="#dc2626")
    box(4.25, 3.55, 3.2, 0.50, "Load Dashboard & KPI Totals")
    box(4.25, 2.55, 3.6, 0.50, "Add / Edit / Delete / Filter Expenses")
    box(4.25, 1.55, 3.4, 0.50, "Generate Statement (CSV / PDF)")
    box(4.25, 0.55, 2.2, 0.42, "Logout & End", shape="oval", color="#ccfbf1", edge="#0f766e")

    arrow(4.25, 6.45, 4.25, 6.07)
    arrow(4.25, 5.53, 4.25, 5.15)
    arrow(2.92, 4.7, 2.43, 4.7, "No")
    ax.plot([1.4, 1.4, 2.82], [4.96, 5.8, 5.8], color="#334155", lw=1.3)
    ax.annotate("", xy=(2.82, 5.8), xytext=(2.6, 5.8), arrowprops=dict(arrowstyle="->", lw=1.3, color="#334155"))
    arrow(4.25, 4.25, 4.25, 3.83, "Yes")
    arrow(4.25, 3.28, 4.25, 2.83)
    arrow(4.25, 2.28, 4.25, 1.83)
    arrow(4.25, 1.28, 4.25, 0.80)

    plt.tight_layout()
    plt.savefig(filename, dpi=300)
    plt.close()


# ==========================================
# 2. WORD DOCUMENT (.DOCX) BUILDER
# ==========================================

def set_cell_shading(cell, color_hex):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)

def add_styled_table(doc, headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    hdr_cells = table.rows[0].cells
    for i, h_text in enumerate(headers):
        set_cell_shading(hdr_cells[i], "0F766E")
        p = hdr_cells[i].paragraphs[0]
        run = p.add_run(h_text)
        run.bold = True
        run.font.color.rgb = RGBColor(255, 255, 255)
        run.font.size = Pt(9.5)

    for r_idx, row_data in enumerate(rows):
        row_cells = table.rows[r_idx + 1].cells
        bg = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            set_cell_shading(row_cells[c_idx], bg)
            p = row_cells[c_idx].paragraphs[0]
            run = p.add_run(str(val))
            run.font.size = Pt(9)
    doc.add_paragraph()

def build_srs_docx(output_path="MedTrack_SRS_Document.docx"):
    draw_use_case_diagram()
    draw_class_diagram()
    draw_flowchart()

    doc = Document()

    # Title Page
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_p.paragraph_format.space_before = Pt(72)
    r1 = title_p.add_run("SOFTWARE REQUIREMENTS SPECIFICATION (SRS)\n")
    r1.bold = True
    r1.font.size = Pt(22)
    r1.font.color.rgb = RGBColor(15, 118, 110)

    r2 = title_p.add_run("MedTrack: Health Expense Tracker\n\n")
    r2.bold = True
    r2.font.size = Pt(16)
    r2.font.color.rgb = RGBColor(30, 41, 59)

    r3 = title_p.add_run("Prepared in accordance with IEEE Std 830 / ISO/IEC/IEEE 29148\nVersion 1.0 | November 2026")
    r3.font.size = Pt(11)
    r3.font.color.rgb = RGBColor(100, 116, 139)

    doc.add_page_break()

    # Section 1
    doc.add_heading("1. Introduction", level=1)
    doc.add_heading("1.1 Purpose", level=2)
    doc.add_paragraph(
        "This Software Requirements Specification (SRS) defines the functional, non-functional, interface, and data "
        "requirements for MedTrack (Health Expense Tracker). It serves as the formal engineering baseline for the "
        "5-member development team, faculty evaluators, and testers across all phases of the software lifecycle."
    )

    doc.add_heading("1.2 Scope", level=2)
    doc.add_paragraph(
        "MedTrack is a web-based personal healthcare financial management system built to replace scattered paper receipts "
        "and manual spreadsheets. In-scope capabilities include role-based authentication (User/Admin), full CRUD "
        "expense tracking, category and date-range filtering, real-time daily/monthly/yearly totals, interactive spending "
        "charts, and CSV/PDF report exports. Direct payment gateways, insurance claims, and clinical diagnosis are excluded from Version 1.0."
    )

    doc.add_heading("1.3 Definitions, Acronyms, and Abbreviations", level=2)
    add_styled_table(doc, ["Term / Acronym", "Definition"], [
        ["SRS", "Software Requirements Specification"],
        ["CRUD", "Create, Read, Update, Delete database operations"],
        ["RBAC", "Role-Based Access Control (Regular User vs. System Administrator)"],
        ["RTM", "Requirements Traceability Matrix linking requirements to test cases"],
        ["CSV", "Comma-Separated Values export format for spreadsheet analysis"]
    ])

    # Section 2
    doc.add_heading("2. Overall Description", level=1)
    doc.add_heading("2.1 Product Perspective & Operating Environment", level=2)
    doc.add_paragraph(
        "MedTrack operates as a three-tier web application powered by Python (Flask) on the backend, SQLite 3 with "
        "enforced foreign keys (health_expense.db) for persistence, and a responsive HTML5, Bootstrap 5, and Chart.js "
        "frontend accessible across desktop and mobile browsers."
    )

    doc.add_heading("2.2 User Classes and Characteristics", level=2)
    add_styled_table(doc, ["User Class", "Role Identifier", "Key Responsibilities"], [
        ["Regular User", "role = 'user'", "Register, authenticate, record/edit/delete personal health expenses, filter history, view charts, and export CSV/PDF statements."],
        ["System Administrator", "role = 'admin'", "Inherits all Regular User functions plus access to /admin to manage medical categories and oversee registered accounts."]
    ])

    # Section 3
    doc.add_heading("3. System Features (Functional Requirements)", level=1)
    add_styled_table(doc, ["Req ID", "Feature Name", "Priority", "Specification & Validation Rules"], [
        ["FR-01", "User Registration", "Essential", "Register using Name, unique Email, and Password. Hashes passwords via Werkzeug; first user receives 'admin' role."],
        ["FR-02", "User Authentication", "Essential", "Authenticate credentials against stored password hashes; create server session or display invalid credential alert."],
        ["FR-03", "Logout & Route Guard", "Essential", "Clear session on /logout and redirect unauthenticated requests to /dashboard, /report, or /admin back to /login."],
        ["FR-04", "Add Health Expense", "Essential", "Record expense_date, category_id, amount (> 0), and description. Rejects empty fields or non-positive amounts."],
        ["FR-05", "View Expense History", "Essential", "Display user-specific expenses sorted by expense_date DESC with category badges and formatted INR totals."],
        ["FR-06", "Edit Expense Record", "Essential", "Update date, category, amount, or description of an existing record owned by the logged-in user via modal."],
        ["FR-07", "Delete Expense Record", "Essential", "Remove an expense owned by the logged-in user following confirmation prompt."],
        ["FR-08", "Automated Totals", "Essential", "Calculate Today's Spending, This Month, This Year, and Filtered Total dynamically."],
        ["FR-09", "Multi-Criteria Filtering", "Essential", "Filter expense history by category_id, start_date–end_date range, or both with one-click reset."],
        ["FR-10", "Category Visualization", "Conditional", "Render an interactive Doughnut Chart illustrating proportional spending across medical categories."],
        ["FR-11", "Statement & Export", "Essential", "Generate date-bounded statements (/report), log metadata in reports table, and export CSV or print-ready PDF."],
        ["FR-12", "Admin Panel", "Conditional", "Allow admins to add unique medical categories and inspect registered user accounts; block non-admins."]
    ])

    # Section 4: Diagrams
    doc.add_heading("4. System Models & Behavioral Diagrams", level=1)

    doc.add_heading("4.1 Use Case Diagram", level=2)
    doc.add_paragraph("Figure 1 illustrates the interactions between Regular Users, System Administrators, and MedTrack core use cases.")
    doc.add_picture("use_case_diagram.png", width=Inches(6.2))
    p_cap1 = doc.add_paragraph("Figure 1: MedTrack Use Case Diagram")
    p_cap1.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_heading("4.2 UML Class Diagram", level=2)
    doc.add_paragraph("Figure 2 depicts the domain entities, attributes, methods, and multiplicity relationships across the application.")
    doc.add_picture("class_diagram.png", width=Inches(6.4))
    p_cap2 = doc.add_paragraph("Figure 2: MedTrack UML Class Diagram")
    p_cap2.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_heading("4.3 End-to-End Application Flowchart", level=2)
    doc.add_paragraph("Figure 3 outlines the control flow from user authentication through expense management and report generation.")
    doc.add_picture("system_flowchart.png", width=Inches(5.4))
    p_cap3 = doc.add_paragraph("Figure 3: MedTrack System Control Flowchart")
    p_cap3.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Section 5: NFRs
    doc.add_heading("5. Non-Functional Requirements (NFRs)", level=1)
    add_styled_table(doc, ["NFR ID", "Quality Attribute", "Measurable Requirement"], [
        ["NFR-01", "Credential Security", "All passwords must be salted and hashed via werkzeug.security.generate_password_hash; plaintext storage is prohibited."],
        ["NFR-02", "Tenant Data Isolation", "All expense queries and mutations must filter by session['user_id'] to prevent cross-user data access."],
        ["NFR-03", "Response Latency", "Dashboard aggregations and report queries for up to 10,000 records shall complete within 500 ms."],
        ["NFR-04", "Referential Integrity", "SQLite PRAGMA foreign_keys = ON must enforce ON DELETE CASCADE for users and ON DELETE RESTRICT for categories."],
        ["NFR-05", "Zero-Config Portability", "Database tables and default medical categories must auto-initialize on first startup without manual SQL scripts."]
    ])

    # Section 6: Data Dictionary & RTM
    doc.add_heading("6. Relational Data Dictionary & Traceability Matrix", level=1)

    doc.add_heading("6.1 Database Schema Dictionary", level=2)
    add_styled_table(doc, ["Table Name", "Columns & Keys", "Description"], [
        ["users", "user_id (PK), name, email (UNIQUE), password_hash, role", "Stores registered user credentials and RBAC role ('user' or 'admin')."],
        ["categories", "category_id (PK), category_name (UNIQUE)", "Stores default and admin-added healthcare expense categories."],
        ["expenses", "expense_id (PK), user_id (FK), category_id (FK), expense_date, amount, description", "Stores itemized medical spending linked to users and categories."],
        ["reports", "report_id (PK), user_id (FK), start_date, end_date, total_amount, generated_at", "Logs audit history of generated user expense statements."]
    ])

    doc.add_heading("6.2 Requirements Traceability Matrix (RTM)", level=2)
    add_styled_table(doc, ["Req ID", "Implementing Route / Function", "Test Case ID", "Verification Outcome"], [
        ["FR-01, FR-02", "register(), login()", "TC01, TC02", "Pass — Valid logins succeed; invalid credentials blocked."],
        ["FR-04", "add_expense()", "TC03, TC04", "Pass — Invalid/blank amounts rejected; 4 sample entries saved."],
        ["FR-05, FR-06, FR-07", "dashboard(), edit_expense(), delete_expense()", "TC05, TC06, TC07", "Pass — History rendered; inline modal edit and delete verified."],
        ["FR-08, FR-09, FR-10", "dashboard(), categoryChart", "TC08, TC09", "Pass — Category filter and exact ₹4,250.00 sum verified."],
        ["FR-11", "report()", "TC10", "Pass — Statement generated with CSV and PDF export."],
        ["FR-03, FR-12", "logout(), admin()", "TC11", "Pass — Post-logout direct URL access redirected to /login."]
    ])

    doc.save(output_path)

    # Clean up temporary PNG files
    for img in ["use_case_diagram.png", "class_diagram.png", "system_flowchart.png"]:
        if os.path.exists(img):
            os.remove(img)

    print(f"Successfully generated: {os.path.abspath(output_path)}")

if __name__ == "__main__":
    build_srs_docx()