# FastAPI Bearer Token Example

A lightweight FastAPI example demonstrating API key protection, user registration, password hashing, JWT bearer token authentication, PostgreSQL persistence, and a protected profile endpoint.

## Background

This project was built after following Dave Ebbelaar's FastAPI tutorial and extends the original example with additional authentication features. I built it on my own without an AI coding assistant, using search and AI chat only for examples and clarification.

- Tutorial: [FastAPI for AI Projects - Getting Started in 15 Minutes](https://www.youtube.com/watch?v=-IaCV5-mlSk)
- Reference repository: [daveebbelaar/fastapi-tutorial](https://github.com/daveebbelaar/fastapi-tutorial/tree/main)
- Best practices reference: [zhanymkanov/fastapi-best-practices](https://github.com/zhanymkanov/fastapi-best-practices)

## Features

- **API key protection**: Endpoints require a valid `api_key` header.
- **User registration**: Creates users with PBKDF2-HMAC-SHA256 password hashing and per-user salts.
- **PostgreSQL persistence**: Users are stored in PostgreSQL using `psycopg2`, with the `users` table created automatically on first use.
- **JWT token issuance**: Returns a signed JSON Web Token (via PyJWT) on successful login.
- **Protected profile endpoint**: Verifies the bearer token and resolves the current user from the database.
- **Request validation**: Uses Pydantic models for request payload validation.
- **Configuration management**: Loads API, database, and JWT configuration from environment variables using `pydantic-settings`.

## Technology Stack

- Python 3.14
- [FastAPI](https://fastapi.tiangolo.com/)
- [Uvicorn](https://www.uvicorn.org/)
- [Pydantic](https://docs.pydantic.dev/) / [pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/)
- [PostgreSQL](https://www.postgresql.org/)
- [psycopg2](https://www.psycopg.org/)
- [PyJWT](https://pyjwt.readthedocs.io/)
- [uv](https://docs.astral.sh/uv/)

## Project Structure

```text
.
├── docs/
│   └── README.md                 # Implementation and best-practices notes
├── src/
│   └── app/
│       ├── main.py               # FastAPI app initialization and router registration
│       ├── database/
│       │   └── connection.py     # PostgreSQL connection helper
│       ├── models/
│       │   └── user.py           # User model
│       ├── repositories/
│       │   └── user_repository.py # User persistence queries and table setup
│       └── auth/
│           ├── config.py         # Environment-based settings (API key, database, JWT)
│           ├── dependencies.py   # API key and bearer token dependencies
│           ├── endpoint.py       # Auth endpoint handlers
│           ├── jwt_service.py    # JWT creation and verification
│           ├── router.py         # Auth router configuration
│           ├── schemas.py        # Pydantic request models
│           └── service.py        # Registration, login, and password hashing logic
├── .env                          # Local environment variables (not committed)
├── pyproject.toml
└── uv.lock
```

## Getting Started

### Prerequisites

- Python 3.14
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- A running PostgreSQL instance

### Installation

Clone the repository and install dependencies:

```bash
uv sync
```

### Configuration

Create a `.env` file in the project root:

```env
API_KEY=your_api_key_here
DATABASE_URL=postgresql://user:password@localhost:5432/your_database
JWT_SECRET=your_long_random_secret
JWT_ALGORITHM=HS256
```

The application reads these values through `pydantic-settings`:

- `API_KEY`: expected value for the `api_key` request header.
- `DATABASE_URL`: PostgreSQL DSN passed directly to `psycopg2.connect(...)`.
- `JWT_SECRET`: secret used to sign and verify JWT access tokens. Use a strong, random value.
- `JWT_ALGORITHM`: signing algorithm, for example `HS256`.

All four fields are required; the application fails at startup if any are missing. The `.env` file is loaded from the project root, and the `users` table is created automatically on first use, so no migrations are needed.

### Running the Application

From the `src` directory, start the development server:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

- API: `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/docs`

## API Reference

The authentication endpoints require the `api_key` header. The profile endpoint additionally requires a bearer token.

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `POST` | `/auth/register` | `api_key` header | Register a new user |
| `POST` | `/auth/login` | `api_key` header | Authenticate a user and issue an access token |
| `GET` | `/auth/profile` | `api_key` header + Bearer token | Return the authenticated user's profile |

### Register

**Request**

```bash
curl -X POST "http://127.0.0.1:8000/auth/register" \
  -H "Content-Type: application/json" \
  -H "api_key: your_api_key_here" \
  -d '{"username": "johndoe", "password": "secret123"}'
```

**Success Response** (`201 Created`)

```json
{
  "message": "Success"
}
```

**Conflict Response** (`409 Conflict`)

```json
{
  "message": "Already Exist"
}
```

### Login

**Request**

```bash
curl -X POST "http://127.0.0.1:8000/auth/login" \
  -H "Content-Type: application/json" \
  -H "api_key: your_api_key_here" \
  -d '{"username": "johndoe", "password": "secret123"}'
```

**Success Response** (`200 OK`)

```json
{
  "message": "Success",
  "access_token": "<token>"
}
```

**Unauthorized Response** (`401 Unauthorized`)

```json
{
  "message": "Fail"
}
```

### Profile

**Request**

```bash
curl -X GET "http://127.0.0.1:8000/auth/profile" \
  -H "api_key: your_api_key_here" \
  -H "Authorization: Bearer <token>"
```

**Success Response** (`200 OK`)

```json
{
  "id": 1,
  "username": "johndoe"
}
```

## Limitations

- **Current token lifecycle**: Access tokens are signed JWTs but do not include an expiry claim or a refresh/revocation mechanism.
- **Lazy schema creation**: The `users` table is created on first use rather than through managed migrations.
- **Demonstration scope**: The authentication flow is intentionally simple and intended for learning purposes.
- **No automated tests**: There is currently no test suite covering the authentication flow.

## Roadmap

- Add token expiry and refresh/revocation support.
- Introduce database migrations instead of lazy table creation.
- Add automated tests and validation checks.
- Expand API documentation and deployment guidance.

## References

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [FastAPI for AI Projects - Getting Started in 15 Minutes](https://www.youtube.com/watch?v=-IaCV5-mlSk)
- [Dave Ebbelaar FastAPI Tutorial](https://github.com/daveebbelaar/fastapi-tutorial/tree/main)
- [FastAPI Best Practices](https://github.com/zhanymkanov/fastapi-best-practices)

## License

This project is licensed under the [MIT License](LICENSE).