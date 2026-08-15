# FlyRank Auth API

A secure backend API built with **FastAPI** and **Supabase Auth** that handles user
sign up, log in, and log out, verifies JSON Web Tokens (JWTs), and protects
specific routes so they only respond to authenticated users.

Built as part of the FlyRank Internship — Backend Track, Week 2, Assignment A4.

## Tech Stack

- **Language / Framework:** Python 3.13, FastAPI
- **Identity Provider:** Supabase Auth
- **Docs:** Swagger UI (auto-generated at `/docs`)
- **Auth:** Bearer token (JWT) via `HTTPBearer`

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/mohamedaahmed6541/flyrank-auth-api
cd flyrank-auth-api
```

### 2. Create a virtual environment and install dependencies

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate  # macOS/Linux

pip install fastapi uvicorn python-dotenv supabase
```

### 3. Configure environment variables

Copy `.env.example` to `.env` and fill in your own Supabase project values:

```bash
cp .env.example .env
```

```dotenv
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_publishable_key
PORT=8000
```

Get these from your [Supabase Dashboard](https://supabase.com) → Project Settings → API Keys.
**Never** use the `service_role` / secret key here — only the publishable (anon) key.

### 4. Run the server

```bash
uvicorn main:app --reload --port 8000
```

Server runs at `http://localhost:8000`. Interactive API docs at `http://localhost:8000/docs`.

## API Reference

| Method | Endpoint                | Purpose                          | Auth required |
|--------|--------------------------|-----------------------------------|----------------|
| POST   | `/auth/signup`           | Create a new user account         | No             |
| POST   | `/auth/login`             | Authenticate & return a JWT       | No             |
| POST   | `/auth/logout`            | End the user's session            | Yes (Bearer)   |
| GET    | `/protected/profile`      | Read the logged-in user's profile | Yes (Bearer)   |
| GET    | `/protected/dashboard`    | Example second protected route    | Yes (Bearer)   |
| GET    | `/public/info`            | Read public, open data            | No             |

### Status codes used

| Code | Meaning                                    |
|------|---------------------------------------------|
| 200  | Success (login, profile read)                |
| 201  | User created (signup)                        |
| 204  | Success, no content (logout)                 |
| 400  | Bad request — missing email/password         |
| 401  | Missing, malformed, invalid, or expired token |

## How auth works

1. Client sends email/password to `/auth/signup` or `/auth/login`.
2. Supabase validates credentials and returns a JWT (`access_token`).
3. Client sends that token on protected routes via:
   `Authorization: Bearer <token>`
4. A shared FastAPI dependency (`get_current_user`) verifies the token with
   Supabase on every protected route before the route logic runs.

## Swagger UI

Interactive docs with a bearer-token "Authorize" flow are available at `/docs`.

![Swagger UI screenshot](screenshots/swagger-profile-200.png)

## Testing

```bash
# Sign up
curl -i -X POST http://localhost:8000/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'

# Log in
curl -i -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'

# Access protected route (use access_token from login)
curl -i http://localhost:8000/protected/profile \
  -H "Authorization: Bearer <ACCESS_TOKEN>"
```

## Notes

- Passwords are never handled or hashed by this server — Supabase Auth manages
  that entirely.
- The `anon`/publishable key is safe for client-side use; the `service_role`
  key is never used in this project.