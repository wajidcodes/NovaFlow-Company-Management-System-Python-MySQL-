# ✨ NovaFlow Enterprise System


**NovaFlow** is a modern, robust desktop application designed to streamline enterprise resource management. From employee tracking to inventory control, NovaFlow provides a unified interface for managing your business operations.

---

## Key Features

### 🔐 Secure Authentication
- **Modern Login UI**: Split-screen design with a dark aesthetic.
- **Secure Hashing**: Passwords are salted and hashed for maximum security.
- **Password Recovery**: Integrated "Forgot Password" flow with email verification (simulation).

### 👥 Human Resources
- **Employee Management**: detailed profiles including specialized fields for Salesmen, HODs, and Supervisors.
- **Compensation Tracking**: Dynamic salary fields based on employee roles (Hourly vs Fixed vs Commission).
- **Department Hierarchy**: Manage departments, locations, and Head of Department (HOD) assignments.

### 📦 Inventory & Logistics
- **Multi-Warehouse Support**: Create and manage warehouses with assigned supervisors.
- **Product Catalog**: Global product registry with detailed specifications.
- **Stock Management**: Track stock levels across different warehouse locations.

### 📊 Project & Work Logs
- **Project Tracking**: Manage generic projects with budgets, timelines, and locations.
- **Work Logs**: Employees can submit daily work hours logged against specific projects.

### 📤 Data Export
- **CSV Export**: Export employees, orders and products to CSV files with `python export_data.py` — no new dependency, read-only, the main app is untouched. See [CSV Export](#csv-export) below.

## Screenshots

![NovaFlow login screen](Images/novaflow_login_screenshot.png)

*Login screen of the NovaFlow desktop app.*

---

## UI/UX Design
The application features a custom **Dark Navy (#0f172a)** theme, providing a professional and consistent user experience.
- **Consistent Headers**: All dialogs share a unified branding style.
- **Validation**: Real-time form validation with clear error messages.
- **Responsive Forms**: Scrollable inputs for data-heavy entry screens.

### Light theme

A toggle button at the top-right of the window switches between the dark navy theme and a light theme. The ttk styles and the window background switch with it. Some widgets with hard-coded colours keep their colours until the view is recreated. The light theme lives in `Style/light_theme.py` and the toggle button in `Style/theme_toggle.py`.

---

## Technology Stack
- **Language**: Python 3.x
- **GUI Framework**: Tkinter (Native)
- **Database**: MySQL (via `pymysql`)
- **Assets**: PIL (Pillow) for image rendering
- **Configuration**: python-dotenv for loading `.env` environment variables

---

## Project Structure

```text
.
├── main.py                 # Application entry point
├── export_data.py          # Standalone CSV export runner
├── Database/               # schema.sql, Schema_legacy.sql, add_project.sql
├── config/                 # Database configuration (database.py)
├── dialogs/                # UI dialogs
├── models/                 # Data models
├── services/               # Business logic (includes export_service.py)
├── utils/                  # Helper utilities
├── views/                  # UI views
├── Users/                  # User-related modules
├── Style/                  # UI styling
├── Images/                 # Image assets
├── requirements.txt        # Python dependencies
├── REQUIREMENTS.md         # System requirements
├── .env.example            # Example environment variables
└── LICENSE.md              # MIT License
```

---

## Installation & Setup

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/wajidcodes/NovaFlow-Company-Management-System-Python-MySQL-.git
    cd NovaFlow-Company-Management-System-Python-MySQL-
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up MySQL (required — the app cannot run without it)**
    - Install **MySQL 8.0 or higher** and make sure the server is running.
    - Import the schema. This creates the `company_management` database, 18 tables, and seed data (40 people, plus departments, projects, products and orders):
      ```bash
      mysql -u root -p < Database/schema.sql
      ```
    - Copy `.env.example` to `.env` and fill in your MySQL credentials:
      ```bash
      cp .env.example .env
      ```
      The app reads `DB_HOST`, `DB_USER`, `DB_PASSWORD` and `DB_NAME` from `.env`, so there is no need to edit `config/database.py`.
    - **Why this step is required:** the login screen checks your email and password against the database on the first attempt (`services/auth_service.py` calls `get_db_connection()`), so without a running MySQL server, the imported schema and a filled `.env`, you cannot get past login. There is no offline or demo mode.
    - **Demo login (seed data):** after importing the schema, sign in with `wajid.ali@company.com` / `password123`. This is a seeded demo account from `Database/schema.sql` — change its password before any real use.

4.  **Run the Application**
    ```bash
    python main.py
    ```

---

## 📤 CSV Export
Export employees, orders and products to CSV files. The export code lives in two new files that only read through the existing repositories — nothing in the main app imports them, so the app works exactly as before even if they are removed.
- `services/export_service.py` — `ExportService` with `export_employees`, `export_orders` and `export_products`. Each method returns the number of data rows written; a file with no matching rows still gets its header row. Uses only Python's standard `csv` module, no new dependency.
- `export_data.py` — standalone command-line runner for the export service.
**Run it** (needs the same MySQL setup as the main app — imported schema and a filled `.env`, see [Installation & Setup](#installation--setup)):
```
python export_data.py
python export_data.py --only employees orders
python export_data.py --output-dir my_exports
```
By default it writes all three files into an `exports/` folder:
| File | Columns |
| --- | --- |
| `employees.csv` | person_id, name, email, person_type, department_name, phone, is_active, supervisor_name, salary_rate |
| `orders.csv` | order_id, order_date, total_amount, status, customer_name, salesman_name, salesman_id, customer_id |
| `products.csv` | product_id, product_name, product_type, unit_price, warehouse_name, qty, reorder_level, warehouse_product_id, warehouse_id |

Filters work the same as the repositories: `export_employees` takes `department_id`, `supervisor_id`, `person_type`, `is_active` and `search_term`; `export_orders` takes `salesman_id`, `status` and `search_term`; `export_products` takes `supervisor_id` and `search_term`.
**Note:** the export has not been run against a live MySQL database yet, and there is no button for it in the app UI — it is a command-line tool for now.

---

## 📄 License
This project is licensed under the MIT License - see the [LICENSE.md](LICENSE.md) file for details.

---

<p align="center">
  Built with ❤️ by <a href="https://github.com/wajidcodes">Wajid Ali</a> · <a href="https://wajidali-portfolio.vercel.app">Portfolio</a>
</p>
