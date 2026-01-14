# Employee Management API

## Domain / Purpose
This is a secure REST API designed to manage employees in a company. It supports CRUD operations, authentication, pagination, filtering, and validation.

## Tech Stack
- **Python 3.10+**
- **FastAPI**
- **SQLAlchemy + SQLite**
- **JWT Authentication**
- **Pytest**

## Installation

1.  **Clone the repository** (or navigate to the project directory).
2.  **Create a virtual environment** (recommended):
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```
3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Running the Application

Start the server using Uvicorn:

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## API Documentation (Swagger UI)

Navigate to `http://127.0.0.1:8000/docs` to see the interactive API documentation.

## Authentication

All employee endpoints are protected. You must first obtain a token.

**Endpoint:** `POST /token`
- **Username:** `admin`
- **Password:** `admin`

**Response:**
```json
{
  "access_token": "your_jwt_token",
  "token_type": "bearer"
}
```

Use this token in the header for subsequent requests:
`Authorization: Bearer your_jwt_token`

## Postman Testing Flow

1.  **Get Token**:
    - Method: POST
    - URL: `http://127.0.0.1:8000/token`
    - Body (form-data): `username=admin`, `password=admin`
    - Copy the `access_token` from the response.

2.  **Create Employee**:
    - Method: POST
    - URL: `http://127.0.0.1:8000/api/employees/`
    - Auth: Bearer Token (paste token)
    - Body (JSON):
      ```json
      {
        "name": "John Doe",
        "email": "john@example.com",
        "department": "Engineering",
        "role": "Developer"
      }
      ```

3.  **List Employees**:
    - Method: GET
    - URL: `http://127.0.0.1:8000/api/employees/?page=1&department=Engineering`

4.  **Get Employee by ID**:
    - Method: GET
    - URL: `http://127.0.0.1:8000/api/employees/1/`

5.  **Update Employee**:
    - Method: PUT
    - URL: `http://127.0.0.1:8000/api/employees/1/`
    - Body (JSON): `{"role": "Senior Developer"}`

6.  **Delete Employee**:
    - Method: DELETE
    - URL: `http://127.0.0.1:8000/api/employees/1/`

## Testing

Run the unit tests using pytest:

```bash
pytest
```
