# Trekking Management Application

A web-based Trekking Management Application built using Flask, SQLite and Jinja2.

This is a college project. The app manages trekking activities and gives different access to Admin, Trek Staff and Trekkers (Users) based on their role.

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- HTML
- CSS
- Jinja2

## User Roles

### Admin
- Logs in using admin credentials
- Can access the Admin Dashboard
- Manages trekking related information
- Manages users and staff

### Trek Staff
- Registers an account
- Logs in to the application
- Accesses the Staff Dashboard
- Manages the treks assigned to them

### Trekker (User)
- Registers an account
- Logs in to the application
- Accesses the User Dashboard
- Views available treks
- Books treks

## How Roles Work

Roles are stored in the database as numbers:

- `0` - Admin
- `1` - Staff
- `2` - User / Trekker

The Admin account is not created through the normal registration page. It is created separately using `create_db.py`.

## Database

SQLite is used as the database, and the tables are created using SQLAlchemy models.

Main tables:

- `user_credentials`
- `trekker_profile`
- `staff_profile`

The database is created by running a script, so tables don't need to be created manually.

## Project Structure

```text
TrekkingManagementApplication/
│
├── application/
│   ├── controller.py
│   └── models.py
│
├── static/
│   └── style.css
│
├── templates/
│   ├── login_page.html
│   ├── register_page.html
│   ├── admin_dashboard.html
│   ├── staff_dashboard.html
│   ├── user_dashboard.html
│   └── create_trek.html
│
├── app.py
├── create_db.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/25f3002998/TrekkingManagementApplication_25f3002998.git
cd TrekkingManagementApplication
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Database Setup

Run `create_db.py` to create the database tables and set up the Admin account.

```bash
python create_db.py
```

The script will:

1. Create the database tables if they don't already exist.
2. Ask for the Admin email.
3. Ask for the Admin password.
4. Create the Admin account.

Example:

```text
Enter admin email to create (leave blank to skip admin creation): admin@gmail.com
Enter admin password: 123456
Admin user created with provided credentials.
```

The database file is created at:

```text
instance/tma.sqlite3
```

The `.sqlite3` file is not uploaded to GitHub (it's listed in `.gitignore`), since anyone can generate their own by running `create_db.py`. This also means no admin password ever needs to be written down anywhere — each person sets their own when they run the script.

## Running the Application

```bash
python app.py
```

Then open:

```text
http://127.0.0.1:5000/
```

## Login

Log in with the Admin email/password you set during `create_db.py`, or register a new Staff/User account from the registration page.

## Notes

- SQLite is used for local development only.
- `create_db.py` should be run once before starting the app for the first time.
- `create_db.py` is kept in the repository since it shows the database is created programmatically, which the project statement requires.
