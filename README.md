# SkillConnect — Freelance Marketplace API

SkillConnect is a freelance marketplace backend built with **Django** and **Django REST Framework**. It connects clients who need services with freelancers who offer professional skills.

Clients can publish projects, review proposals, and select freelancers. Freelancers can create profiles, showcase their skills, and submit proposals. The platform also includes project messaging, payment tracking, reviews, ratings, and role-specific dashboards.

## Features

- **Authentication:** User registration, login, JWT access tokens, token refresh, and current-user details.
- **Freelancer profiles:** Create, view, update, delete, list, and search profiles by skills or location.
- **Project management:** Create, list, search, view, update, complete, and cancel projects.
- **Proposals:** Submit proposals, view proposals, accept or reject proposals, and view proposal details.
- **Messaging:** Send messages between authorised project participants, view project conversations, and mark messages as read.
- **Payment tracking:** Create and view payment records and track their statuses.
- **Reviews and ratings:** Submit and manage reviews, view freelancer reviews, and retrieve average ratings.
- **Dashboards:** Client project statistics and freelancer proposal statistics.
- **Role-based permissions:** Access is restricted according to the user's role and relationship to a project or proposal.

> **Payment note:** The current payment feature tracks payment records and simulated statuses. It does not process real financial transactions.

## Technology Stack

- Python
- Django
- Django REST Framework
- Simple JWT
- SQLite for local development (or the database configured in the project)
- Postman for API testing

## API Base URL

For local development:

```text
http://127.0.0.1:8000/api/
```

All protected endpoints require a valid JWT access token, normally sent using:

```text
Authorization: Bearer <access_token>
```

## API Endpoints

The endpoint list below summarises the implemented API routes. Replace `<id>` with the relevant database ID.

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/accounts/register/` | Register a user |
| POST | `/accounts/login/` | Log in and obtain JWT tokens |
| POST | `/accounts/token/refresh/` | Refresh an access token |
| GET | `/accounts/me/` | Retrieve the authenticated user's details |

### Freelancer Profiles

| Method | Endpoint | Description |
|---|---|---|
| POST | `/freelancers/create/` | Create a freelancer profile |
| GET | `/freelancers/list/` | List freelancer profiles |
| GET | `/freelancers/me/` | Retrieve the current freelancer's profile |
| GET | `/freelancers/<id>/` | Retrieve a freelancer profile |
| PATCH | `/freelancers/update/` | Update the current freelancer's profile |
| DELETE | `/freelancers/delete/` | Delete the current freelancer's profile |

Profile search examples:

```text
GET /freelancers/list/?skills=Django
GET /freelancers/list/?location=Lagos
GET /freelancers/list/?skills=Python&location=Lagos
```

### Projects

| Method | Endpoint | Description |
|---|---|---|
| POST | `/projects/create/` | Create a project |
| GET | `/projects/list/` | List open projects |
| GET | `/projects/my-projects/` | List the authenticated client's projects |
| GET | `/projects/<id>/` | Retrieve project details |
| PATCH | `/projects/<id>/update/` | Update an eligible project |
| POST | `/projects/<id>/complete/` | Mark an in-progress project as completed |
| POST | `/projects/<id>/cancel/` | Cancel an eligible open project |
| GET | `/projects/search/?search=<term>` | Search open projects |
| GET | `/projects/client/dashboard/` | Retrieve client dashboard statistics |

### Proposals

| Method | Endpoint | Description |
|---|---|---|
| POST | `/proposals/create/` | Submit a proposal |
| GET | `/proposals/project/<id>/` | List proposals for a project |
| GET | `/proposals/my-proposals/` | List the authenticated freelancer's proposals |
| GET | `/proposals/<id>/` | Retrieve proposal details |
| POST | `/proposals/<id>/accept/` | Accept a proposal |
| POST | `/proposals/<id>/reject/` | Reject a proposal |
| GET | `/proposals/freelancer/dashboard/` | Retrieve freelancer dashboard statistics |

### Messaging

| Method | Endpoint | Description |
|---|---|---|
| POST | `/messages/send/` | Send a project message |
| GET | `/messages/project/<id>/` | List messages for a project |
| POST | `/messages/<id>/read/` | Mark a received message as read |

### Payments

| Method | Endpoint | Description |
|---|---|---|
| POST | `/payments/create/` | Create a payment tracking record |
| GET | `/payments/list/` | List the authenticated user's payment records |
| GET | `/payments/<id>/` | Retrieve payment details |
| PATCH | `/payments/<id>/update-status/` | Update payment status (admin/staff only) |

### Reviews

| Method | Endpoint | Description |
|---|---|---|
| POST | `/reviews/create/` | Create a review |
| GET | `/reviews/list/` | List reviews |
| GET | `/reviews/freelancer/<id>/` | List reviews for a freelancer |
| GET | `/reviews/freelancer/<id>/rating/` | Retrieve a freelancer's average rating |
| GET, PATCH, PUT, DELETE | `/reviews/<id>/manage/` | Retrieve, update, or delete the review created by the current user |

## Getting Started

### Prerequisites

- Python installed
- Git installed
- A terminal (PowerShell, Command Prompt, or another shell)

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd skillconnect
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the actual URL of your GitHub repository.

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

On Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

On Windows Command Prompt:

```bat
venv\Scripts\activate
```

### 3. Install dependencies

If the repository contains `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Set the required project settings (such as the Django secret key and database credentials) using your local environment configuration. Do not commit secret keys, passwords, database credentials, or private tokens to GitHub.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. (Optional) Create an administrator account

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

The local development server will be available at:

```text
http://127.0.0.1:8000/
```

## Testing

The API endpoints were organised and tested using Postman. To test protected endpoints:

1. Register or log in with a test account.
2. Copy the access token from the login response.
3. In Postman, select **Authorization → Bearer Token**.
4. Add the access token and send the request.
5. Use accounts with the appropriate roles when testing client-only or freelancer-only actions.

Do not publish real access tokens, refresh tokens, passwords, or other credentials.

## Important Business Rules

- Clients create projects; freelancers submit proposals.
- A freelancer cannot submit a proposal to their own project.
- Only the client who owns a project can accept or reject proposals for it.
- Accepting a proposal moves the project to `IN_PROGRESS`; other pending proposals are rejected.
- Only the client and the accepted freelancer can exchange project messages.
- A project must be completed before participants can submit reviews.
- Payment status updates are restricted to administrators/staff in the current implementation.

## Project Structure

The project is organised into Django apps for the main areas of functionality:

```text
skillconnect/
├── accounts/
├── freelancers/
├── projects/
├── proposals/
├── messaging/
├── payments/
├── reviews/
├── manage.py
└── README.md
```

Your repository may contain additional configuration, migration, and test files.

## Future Improvements

- Integrate a secure payment provider with server-side payment verification.
- Add automated tests for models, serializers, permissions, and API views.
- Add API schema documentation (for example, OpenAPI/Swagger).
- Deploy the API and configure production settings.
- Add pagination and further search/filter options where appropriate.

## Author

Developed as a Django REST Framework backend project.
