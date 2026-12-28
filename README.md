# Expense Tracker

A full-stack Expense Tracker application built with **FastAPI, PostgreSQL, SQLAlchemy, and HTML, CSS & JavaScript**. It allows users to manage their daily expenses, track spending habits, and visualize financial data through interactive charts.

## Features

- **User Authentication:** User registration and login with JWT authentication.
- **Expense Management:** Add, view, edit, and delete expenses.
- **Expense Filtering:** Filter expenses by category and date range.
- **Sorting:** Sort expenses by date, amount, and title.
- **Pagination:** Navigate through expense records.
- **Dashboard:** View total expenses, monthly spending, and transaction count.
- **Spending Summary:** View total spending, average expense, and category-wise spending.
- **Data Visualization:** Interactive charts using Chart.js.
- **User Data Protection:** Users can access only their own expense records.

## Technologies Used

### Backend
- Python
- FastAPI
- SQLAlchemy
- Alembic
- PostgreSQL
- JWT Authentication
- Argon2 Password Hashing

### Frontend
- HTML5
- CSS3
- JavaScript
- Chart.js

### Testing and Tools
- Pytest
- HTTPX
- Git and GitHub
- Visual Studio Code
- Swagger UI

## Project Structure

```text
expense_tracker/
│
├── app/
│   ├── auth_routes.py
│   ├── routes.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── security.py
│   └── main.py
│
├── frontend/
│   ├── css/
│   ├── js/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── add-expense.html
│   ├── expenses.html
│   ├── edit-expense.html
│   └── summary.html
│
├── migrations/
├── tests/
├── .env.example
├── .gitignore
├── alembic.ini
└── requirements.txt
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Neeraj-Aswal/expense-tracker.git
cd expense-tracker
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up PostgreSQL

- Install PostgreSQL.
- Create a database named `expense_tracker`.
- Make sure PostgreSQL is running.

### 5. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Update the database credentials and secret key:

```env
DB_USER=your_database_username
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=expense_tracker

SECRET_KEY=your_secure_random_secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**Important:** Never upload your actual `.env` file or expose your database credentials.

### 6. Run database migrations

```bash
alembic upgrade head
```

### 7. Start the backend server

```bash
uvicorn app.main:app --reload
```

Backend URL:

`http://127.0.0.1:8000`

API Documentation:

`http://127.0.0.1:8000/docs`

### 8. Run the frontend

Open `frontend/index.html` using the VS Code Live Server extension.

The frontend communicates with the FastAPI backend running at `http://127.0.0.1:8000`.

## Running Tests

Run the automated backend test suite:

```bash
pytest -q
```

**Latest test result:** 23 tests passed.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a user |
| POST | `/auth/login` | Login and obtain JWT |
| GET | `/expenses/` | Retrieve expenses |
| POST | `/expenses/` | Create an expense |
| GET | `/expenses/{id}` | Retrieve a specific expense |
| PUT | `/expenses/{id}` | Update an expense |
| DELETE | `/expenses/{id}` | Delete an expense |
| GET | `/expenses/summary` | Retrieve spending summary |

Expense endpoints require JWT authentication.

## Future Improvements

- Monthly and yearly spending reports.
- Budget management.
- Expense export to CSV or PDF.
- Improved analytics and visualizations.
- Deployment to a cloud platform.

## Author

**Neeraj Aswal**

GitHub: [Neeraj-Aswal](https://github.com/Neeraj-Aswal)

## License

This project is available for educational and portfolio purposes.
