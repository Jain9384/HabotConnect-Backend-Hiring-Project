# HabotConnect - Employee Management API

A production-ready **Employee Management REST API** built with **FastAPI**. Designed for high performance, ease of use, and strict adherence to RESTful principles.

## 🚀 Key Features

*   **RESTful API**: Clean, resource-oriented URLs and standard HTTP status codes.
*   **Secure Authentication**: JWT (JSON Web Token) based access control.
*   **Database**: SQLite with **SQLAlchemy** ORM (Easily switchable to PostgreSQL/MySQL).
*   **Data Validation**: Robust input validation using **Pydantic**.
*   **Pagination & Filtering**: Efficient data retrieval for large datasets.
*   **Testing**: Comprehensive unit test suite using **Pytest**.
*   **Documentation**: Automatic interactive API docs via Swagger UI.

## 🛠️ Tech Stack

*   **Language**: Python 3.10+
*   **Framework**: FastAPI
*   **Database**: SQLite (SQLAlchemy)
*   **Auth**: OAuth2 with Password Flow + JWT
*   **Testing**: Pytest

---

## 🏁 Quick Start Guide

### 1. Prerequisite
Ensure you have **Python 3.10+** installed.

### 2. Clone the Repository
```bash
git clone https://github.com/Jain9384/HabotConnect-Backend-Hiring-Project.git
cd HabotConnect-Backend-Hiring-Project
```

### 3. Setup Environment
Navigate to the project directory and create a virtual environment (optional but recommended):
```bash
cd habot_connect_api
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the Server
```bash
uvicorn app.main:app --reload
```
The server will start at `http://127.0.0.1:8000`.

---

## 📖 How to Use (API Documentation)

The easiest way to explore and test the API is using the **Swagger UI**.

1.  Open your browser and navigate to:
    👉 **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)**

2.  **Authenticate (Login)**
    *   Click the **Authorize** button (top right).
    *   **Username**: `admin`
    *   **Password**: `admin`
    *   Click **Authorize**.

3.  **Test Endpoints**
    *   **Create Employee**: Expand `POST /api/employees/`, click "Try it out", enter details, and hit Execute.
    *   **List Employees**: Expand `GET /api/employees/`, click "Try it out", and hit Execute.

---

## 🧪 Running Tests

To run the automated test suite:

```bash
# Ensure you are inside the 'habot_connect_api' directory
pytest
```

## 📂 Project Structure

```
habot_connect_api/
├── app/
│   ├── main.py          # App entry point
│   ├── models.py        # Database entities
│   ├── schemas.py       # Pydantic models (Validation)
│   ├── auth.py          # JWT authentication logic
│   ├── crud.py          # Database operations
│   └── routers/         # API Routes (Endpoints)
├── tests/               # Unit tests
├── requirements.txt     # Dependencies
└── README.md            # API specific documentation
```
