# 🧠 TheraScreen

A mental health platform connecting patients with verified therapists. Built with FastAPI, SQLAlchemy, and Jinja2.

---

## Tech Stack

- **Backend** — FastAPI, SQLAlchemy (async), SQLite + aiosqlite
- **Auth** — JWT via cookies, bcrypt password hashing (pwdlib)
- **Frontend** — Jinja2 templates, plain CSS

---

## Project Structure

```
app/
├── api/
│   ├── auth.py          # Login, register routes
│   └── dashboard.py     # Patient dashboard
├── models/
│   ├── user.py          # Patient table
│   ├── therapist.py     # Therapist table
│   └── session.py       # Session table
├── schemas/
│   ├── user.py
│   ├── therapist.py
│   ├── register.py
│   └── auth.py
├── templates/
│   ├── login.html
│   ├── register.html
│   └── dashboard.html
├── database.py
├── utils.py
└── main.py
```

---

## Setup

```bash
# Clone and enter project
git clone https://github.com/YOUR_USERNAME/TheraScreen.git
cd TheraScreen

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env         # then fill in your values
```

**.env**
```
SQLALCHEMY_DATABASE_URL=sqlite+aiosqlite:///./therascreen.db
SECRET_KEY=your-secret-key
ENCODING_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRES_MINUTES=30
```

```bash
# Run the server
python -m uvicorn app.main:app --reload
```

Visit `http://127.0.0.1:8000`

---

## Features

- Patient registration & login with hashed passwords
- Cookie-based JWT authentication
- Patient dashboard showing therapist info & upcoming sessions
- Separate database tables for patients, therapists, and sessions
- Therapist–patient linking via foreign key

---

## Flow

```
Register → Dashboard
Login    → Dashboard
```
