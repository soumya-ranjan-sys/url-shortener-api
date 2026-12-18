# URL Shortener API

A RESTful URL Shortener API built using **Python, FastAPI, SQLAlchemy, and MySQL**.

This project allows users to convert long URLs into short, unique codes and redirect visitors to their original destinations.

## Features

- **URL Shortening:** Generate unique six-character short codes for original URLs.
- **URL Redirection:** Redirect users to the original URL using its short code.
- **Retrieve URLs:** Fetch all stored shortened URLs.
- **Delete URLs:** Delete a shortened URL using its database ID.
- **Input Validation:** Validate incoming URLs using Pydantic.
- **Error Handling:** Handle duplicate short codes and missing URL records.
- **Database Persistence:** Store URL records in MySQL using SQLAlchemy ORM.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API framework |
| Pydantic | Request and response validation |
| SQLAlchemy | ORM and database operations |
| MySQL | Relational database |
| PyMySQL | MySQL database driver |
| Uvicorn | ASGI server |

## Project Structure

```text
url_shortener/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── schemas.py
│
├── .gitignore
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API health check |
| POST | `/shorten` | Create a shortened URL |
| GET | `/urls` | Retrieve all shortened URLs |
| GET | `/{short_code}` | Redirect to the original URL |
| DELETE | `/urls/{url_id}` | Delete a shortened URL |

## Example Usage

### 1. Shorten a URL

**POST** `/shorten`

Request body:

```json
{
  "original_url": "https://www.google.com"
}
```

Example response:

```json
{
  "original_url": "https://www.google.com/",
  "short_code": "aB12xY"
}
```

### 2. Redirect to Original URL

**GET** `/{short_code}`

Example:

```text
http://127.0.0.1:8000/aB12xY
```

Redirects the user to the original URL.

### 3. Retrieve All URLs

**GET** `/urls`

Returns all stored URL records, including their database IDs, original URLs, and short codes.

### 4. Delete a URL

**DELETE** `/urls/{url_id}`

Example:

```text
DELETE /urls/1
```

Successfully deleted records return a confirmation message. Non-existent records return HTTP 404.

## Installation and Setup

### Prerequisites

- Python 3.10+
- MySQL Server
- Git

### 1. Clone the repository

```bash
git clone https://github.com/soumya-ranjan-sys/url-shortener-api.git
```

```bash
cd url-shortener-api
```

### 2. Create a virtual environment

```bash
python -m venv myenv
```

Activate it on Windows:

```powershell
.\myenv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install fastapi "uvicorn[standard]" sqlalchemy pymysql python-dotenv
```

### 4. Configure MySQL

Create the database:

```sql
CREATE DATABASE url_shortener;
```

Create a `.env` file in the project root directory and add your database connection URL:

```env
DATABASE_URL=mysql+pymysql://root:YOUR_MYSQL_PASSWORD@localhost:3306/url_shortener

### 5. Run the application

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically generates interactive API documentation.

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Learning Outcomes

Through this project, I gained practical experience with:

- Building RESTful APIs using FastAPI.
- Validating API requests and responses using Pydantic.
- Connecting Python applications to MySQL.
- Performing database operations using SQLAlchemy ORM.
- Implementing CRUD operations.
- Handling HTTP exceptions and database integrity errors.
- Managing source code using Git and GitHub.

---

**Author:** soumya-ranjan-sys

**Project:** URL Shortener API