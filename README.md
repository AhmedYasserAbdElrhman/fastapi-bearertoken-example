# FastAPI Bearer Token Example

A lightweight FastAPI example demonstrating API key protection, user registration, password hashing, bearer token authentication, and a protected profile endpoint.

## Background

This project was built after following Dave Ebbelaar's FastAPI tutorial and extends the original example with additional authentication features. I built it on my own without an AI coding assistant, using search and AI chat only for examples and clarification.

- Tutorial: [FastAPI for AI Projects - Getting Started in 15 Minutes](https://www.youtube.com/watch?v=-IaCV5-mlSk)
- Reference repository: [daveebbelaar/fastapi-tutorial](https://github.com/daveebbelaar/fastapi-tutorial/tree/main)
- Best practices reference: [zhanymkanov/fastapi-best-practices](https://github.com/zhanymkanov/fastapi-best-practices)

## Features

- **API key protection**: Endpoints require a valid `api_key` header.
- **User registration**: Creates users with PBKDF2-HMAC-SHA256 password hashing and per-user salts.
- **Login and token issuance**: Returns a bearer access token for valid credentials.
- **Protected profile endpoint**: Resolves the current user from a bearer token.
- **Request validation**: Uses Pydantic models for request payload validation.
- **Configuration management**: Loads API configuration from environment variables using `pydantic-settings`.

## Technology Stack

- Python 3.14
- [FastAPI](https://fastapi.tiangolo.com/)
- [Uvicorn](https://www.uvicorn.org/)
- [Pydantic](https://docs.pydantic.dev/) / [pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/)
- [uv](https://docs.astral.sh/uv/)

## Project Structure

```text
.
├── docs/
│   └── README.md                 # Implementation and best-practices notes
├── src/
│   └── app/
│       ├── main.py               # FastAPI app initialization and router registration
│       ├── database.py           # In-memory user and token storage
│       └── auth/
│           ├── config.py         # Environment-based authentication settings
│           ├── dependencies.py   # API key and bearer token dependencies
│           ├── endpoint.py       # Auth endpoint handlers
│           ├── router.py         # Auth router configuration
│           ├── schemas.py        # Pydantic request models
│           └── service.py        # Registration, login, and token logic
├── .env                          # Local environment variables (not committed)
├── pyproject.toml
└── uv.lock
```

## Getting Started

### Prerequisites

- Python 3.14
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

### Installation

Clone the repository and install dependencies:

```bash
uv sync
```

### Configuration

Create a `.env` file in the project root:

```env
API_KEY=your_api_key_here
```

The application reads `API_KEY` through `pydantic-settings`.

### Running the Application

From the `src/app` directory, start the development server:

```bash
uvicorn main:app --reload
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
  "username": "johndoe"
}
```

## Limitations

- **In-memory storage**: Users and tokens are stored in process memory and are lost when the application restarts.
- **Demonstration scope**: The authentication flow is intentionally simple and intended for learning purposes.
- **No persistence layer**: Database integration has not been implemented yet.

## Roadmap

- Add database integration after further study.
- Improve authentication and token lifecycle management.
- Add automated tests and validation checks.
- Expand API documentation and deployment guidance.

## References

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [FastAPI for AI Projects - Getting Started in 15 Minutes](https://www.youtube.com/watch?v=-IaCV5-mlSk)
- [Dave Ebbelaar FastAPI Tutorial](https://github.com/daveebbelaar/fastapi-tutorial/tree/main)
- [FastAPI Best Practices](https://github.com/zhanymkanov/fastapi-best-practices)

## License

This project is licensed under the [MIT License](LICENSE).