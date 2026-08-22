# FastAPI Blog API

A clean, beginner-friendly Blog REST API built with FastAPI, SQLAlchemy, Pydantic, and JWT authentication.

This project is a practical implementation of core backend concepts: routing, request validation, database models, dependency injection, environment-based configuration, pagination, search, and protected endpoints.

## Why This Project Exists

The goal of this project is to turn FastAPI fundamentals into a working API that feels close to how real backend services are structured. It is intentionally small, but it covers the important pieces that every production API grows from:

- Clear route handlers
- Database-backed persistence
- Pydantic request and response models
- Token-based authentication
- Environment variables for configuration
- Paginated and searchable list endpoints

## Features

- Create, read, update, and delete blog posts
- JWT login flow using OAuth2 password form
- Protected write operations with Bearer token authentication
- SQLAlchemy ORM models
- Pydantic schemas for API validation and responses
- Pagination support for blog listing
- Case-insensitive title search
- Environment-driven database and auth settings
- Interactive API docs through FastAPI Swagger UI

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- Uvicorn
- python-jose
- passlib
- python-dotenv

## Project Structure

```text
fastapi_project/
|-- main.py              # FastAPI app, routes, auth-protected endpoints
|-- database.py          # Database engine, session, and Base setup
|-- models.py            # SQLAlchemy database models
|-- schemas.py           # Pydantic request/response schemas
|-- oauth.py             # JWT creation and token verification
|-- requirements.txt     # Python dependencies
|-- .env.example         # Example environment configuration
`-- .gitignore           # Ignored local/runtime files
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/fastapi-blog-api.git
cd fastapi-blog-api
```

### 2. Create and Activate a Virtual Environment

```bash
python -m venv venv
```

On Windows:

```bash
venv\Scripts\activate
```

On macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

For Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Example local configuration:

```env
DATABASE_URL=sqlite:///./blogs.db
SECRET_KEY=change-this-secret-key
ALGORITHM=HS256
TOKEN_EXPIRY_TIME=30
```

### 5. Run the Application

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive docs:

```text
http://127.0.0.1:8000/docs
```

## Authentication

This project includes a simple login endpoint for learning JWT authentication.

Default login credentials:

```text
username: admin
password: 1234
```

Send credentials to `/login` as form data. The response returns an access token:

```json
{
  "access_token": "your.jwt.token",
  "token_type": "bearer"
}
```

Use that token in protected routes:

```text
Authorization: Bearer your.jwt.token
```

Protected routes:

- `POST /blogs`
- `PUT /blogs/{id}`
- `DELETE /blogs/{id}`

## API Endpoints

| Method | Endpoint | Auth Required | Description |
| --- | --- | --- | --- |
| GET | `/` | No | Health check endpoint |
| POST | `/login` | No | Login and receive a JWT access token |
| POST | `/blogs` | Yes | Create a new blog post |
| GET | `/blogs` | No | Get paginated blog posts |
| GET | `/blogs/{id}` | No | Get a single blog post by ID |
| PUT | `/blogs/{id}` | Yes | Update a blog post |
| DELETE | `/blogs/{id}` | Yes | Delete a blog post |

## Query Parameters

`GET /blogs` supports pagination and search:

```text
GET /blogs?page=1&limit=5&search=fastapi
```

Parameters:

- `page`: Page number, defaults to `1`
- `limit`: Number of records per page, defaults to `5`
- `search`: Optional case-insensitive search by blog title

Example response:

```json
{
  "page": 1,
  "limit": 5,
  "total": 1,
  "data": [
    {
      "id": 1,
      "title": "Learning FastAPI",
      "content": "FastAPI makes backend development fast and clean."
    }
  ]
}
```

## Example Requests

### Login

```bash
curl -X POST "http://127.0.0.1:8000/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=1234"
```

### Create a Blog

```bash
curl -X POST "http://127.0.0.1:8000/blogs" \
  -H "Authorization: Bearer your.jwt.token" \
  -H "Content-Type: application/json" \
  -d "{\"title\":\"Learning FastAPI\",\"content\":\"This is my first FastAPI blog API.\"}"
```

### Get Blogs

```bash
curl "http://127.0.0.1:8000/blogs?page=1&limit=5"
```

### Update a Blog

```bash
curl -X PUT "http://127.0.0.1:8000/blogs/1" \
  -H "Authorization: Bearer your.jwt.token" \
  -H "Content-Type: application/json" \
  -d "{\"title\":\"Updated FastAPI Blog\",\"content\":\"Updated content.\"}"
```

### Delete a Blog

```bash
curl -X DELETE "http://127.0.0.1:8000/blogs/1" \
  -H "Authorization: Bearer your.jwt.token"
```

## Current Scope

This is a learning-focused API, so authentication is intentionally simple. The login credentials are hardcoded in `main.py`, while the `User` model and password hashing setup show the direction for moving toward database-backed users.

Good next improvements would be:

- User registration and database-backed login
- Password hashing during user creation
- Owner-based permissions for blog posts
- Alembic migrations
- Automated tests with pytest
- Docker support
- Better error handling for update operations

## Security Notes

- Keep `.env` out of Git. This project already ignores it.
- Replace `SECRET_KEY` with a strong random value before sharing or deploying.
- Do not use hardcoded credentials in production.
- Use HTTPS when deploying token-based authentication.

## What I Learned

This project helped practice the backbone of modern API development:

- How FastAPI organizes routes and dependencies
- How Pydantic validates incoming data
- How SQLAlchemy maps Python classes to database tables
- How JWT authentication protects routes
- How query parameters make endpoints more useful
- How environment variables keep configuration separate from code

## License

This project is open for learning, experimentation, and improvement.
