# Campus Placement Portal

A Django capstone project for managing campus jobs, internships, and student applications. Students can browse opportunities, apply with an optional cover letter, and track their application status. Placement coordinators can review applications and update decisions.

## Features

- Public job and internship listings with company details and application deadlines.
- Search by title, company name, or location, with job/internship filtering.
- Search filters remembered through Django sessions.
- Paginated opportunity listings and application dashboards.
- Student and Placement Coordinator profile roles.
- Student application submission with duplicate applications prevented by a database constraint.
- A personal dashboard showing only the signed-in student's applications.
- Coordinator dashboard for reviewing applications and changing their status.
- Application statuses: Applied, Shortlisted, Selected, and Rejected.
- Django admin for managing users, profiles, companies, opportunities, and applications.
- Automatic profile creation for new users through a Django signal.
- Read-only REST APIs for opportunities and a student's own applications.
- Session authentication and API token authentication.
- An API logout endpoint that revokes the supplied token.
- Request-timing middleware with terminal logs and a `Server-Timing` response header.
- Environment-based configuration with `python-dotenv`.

## Technology

| Component | Technology |
| --- | --- |
| Backend | Python and Django |
| API | Django REST Framework |
| Database | SQLite |
| Frontend | Django templates, HTML, and CSS |
| Authentication | Django sessions and DRF tokens |
| Configuration | Environment variables and python-dotenv |
| Version control | Git and GitHub |

The current dependency file pins Django 6.1.3 and Django REST Framework 3.18.3. Development has used Python 3.14.

## Local setup — Windows PowerShell

Run commands from PowerShell. A fresh clone starts with an empty database; existing local accounts and sample records are not included in the repository.

### 1. Clone the repository

```powershell
git clone https://github.com/SohamVaidya12/campus-placement-portal.git
Set-Location campus-placement-portal
```

### 2. Create the virtual environment and install dependencies

With Python 3.14 installed:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

These commands use the virtual environment's Python directly, so activating it is optional.

### 3. Configure environment variables

Create your local configuration:

```powershell
Copy-Item .env.example .env
.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_urlsafe(64))"
notepad .env
```

Copy the generated value into `DJANGO_SECRET_KEY`, replacing the example placeholder:

```dotenv
DJANGO_SECRET_KEY=your-generated-secret-key
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
```

Save the file. Keep your real `.env` private; Git ignores it. The committed `.env.example` documents the required variables.

| Variable | Purpose |
| --- | --- |
| `DJANGO_SECRET_KEY` | Required signing secret; use a unique generated value. |
| `DJANGO_DEBUG` | Enables development debugging when set to `True`; defaults to `False` when absent. |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated hostnames, without schemes or port numbers. |

Environment variables already set on the machine take priority over values in `.env`.

### 4. Create the database and administrator

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py check
```

Choose your own administrator username and password.

### 5. Start the development server

```powershell
.\.venv\Scripts\python.exe manage.py runserver 8004
```

Open [the opportunities page](http://127.0.0.1:8004/opportunities/) or [Django admin](http://127.0.0.1:8004/admin/).

## Create accounts and sample opportunities

1. Sign in to Django admin with the superuser account.
2. Under **Users**, create a student account. Its profile is created automatically with the Student role.
3. Create a separate coordinator account and change its profile role to **Placement Coordinator** under **Profiles**.
4. Add a company, then add a job or internship linked to it.
5. Mark the opportunity active and set its application deadline to today or a future date.
6. Sign in as the student through the normal login page and submit an application.
7. Sign in as the coordinator to review the application and update its status.

The coordinator pages check the profile role explicitly. A superuser account also needs the Placement Coordinator profile role to use those pages. A coordinator can use the coordinator dashboard without staff or superuser privileges; Django admin access is managed separately.

There is currently no public self-registration page. Create accounts through Django admin.

## Web pages

Paths below are relative to `http://127.0.0.1:8004`. Replace `<id>` with an existing record ID.

| Path | Purpose | Access |
| --- | --- | --- |
| `/` | Redirect to opportunity listings | Public |
| `/opportunities/` | Browse, search, and filter opportunities | Public |
| `/opportunities/<id>/` | View an opportunity | Public |
| `/accounts/login/` | Sign in | Public |
| `/accounts/logout/` | Sign out using POST | Signed-in user |
| `/applications/apply/<id>/` | Apply to an opportunity using its ID | Student |
| `/applications/mine/` | View personal applications | Student |
| `/applications/coordinator/` | View student applications | Placement Coordinator |
| `/applications/coordinator/<id>/review/` | Review an application using its ID | Placement Coordinator |
| `/admin/` | Manage project records | Authorized staff |

Only active opportunities whose deadlines have not passed are included in the public listings and APIs.

## REST API

| Method | Endpoint | Purpose | Access |
| --- | --- | --- | --- |
| GET | `/opportunities/api/` | List open opportunities | Public |
| GET | `/opportunities/api/<id>/` | Retrieve an open opportunity | Public |
| POST | `/accounts/api/token/` | Exchange username and password for an API token | Valid account credentials |
| GET | `/applications/api/mine/` | List the authenticated student's applications | Student |
| GET | `/applications/api/mine/<id>/` | Retrieve one of that student's applications | Student |
| POST | `/accounts/api/logout/` | Revoke the supplied API token | Valid token |

Both list APIs use pagination with six records per page. Use `?page=2` to request the next page when available. List responses contain `count`, `next`, `previous`, and `results`.

Application APIs are read-only. Submit applications and update their statuses through the role-protected web pages.

### Token authentication example — PowerShell

Keep Django running in one terminal and execute these commands sequentially in a second PowerShell terminal.

Sign in with an existing student account:

```powershell
$portalCredential = Get-Credential -Message "Enter your student account credentials"

$portalLoginBody = @{
    username = $portalCredential.UserName
    password = $portalCredential.GetNetworkCredential().Password
} | ConvertTo-Json

$portalLogin = Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8004/accounts/api/token/" -ContentType "application/json" -Body $portalLoginBody -ErrorAction Stop

$portalHeaders = @{
    Authorization = "Token $($portalLogin.token)"
}
```

Fetch your applications:

```powershell
Invoke-RestMethod -Method Get -Uri "http://127.0.0.1:8004/applications/api/mine/" -Headers $portalHeaders | ConvertTo-Json -Depth 10
```

Revoke the token:

```powershell
Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8004/accounts/api/logout/" -Headers $portalHeaders
```

Requests using that token after revocation return an authentication error. Sign in again to obtain a valid token and rebuild `$portalHeaders`.

Browser logout ends the browser session. API logout revokes the API token. The student application API accepts either a valid student session or a valid student token; the token logout endpoint requires token authentication.

## Request timing

With the server running, a request produces a log entry similar to:

```text
[Request timing] GET /opportunities/ | status=200 | duration=12.34 ms
```

Inspect the response header in PowerShell:

```powershell
$portalResponse = Invoke-WebRequest -Uri "http://127.0.0.1:8004/opportunities/" -UseBasicParsing
$portalResponse.Headers["Server-Timing"]
```

Example output: `django;dur=12.34`. Values vary. This measures Django response preparation, excluding network transfer, browser rendering, and streaming-body iteration.

## Main project files

| Location | Responsibility |
| --- | --- |
| `accounts/` | Profiles, role definitions, signals, login, and token authentication |
| `opportunities/` | Companies, job/internship listings, search, and public APIs |
| `applications/` | Student submissions, coordinator reviews, and personal application APIs |
| `placement_portal/settings.py` | Application and environment configuration |
| `placement_portal/urls.py` | Main URL routing |
| `placement_portal/middleware.py` | Request timing |
| `manage.py` | Django management commands |
| `requirements.txt` | Pinned Python dependencies |
| `.env.example` | Example environment configuration |
| `.gitignore` | Exclusions for local secrets, database, and virtual environment |

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Browser reports connection refused | Start Django and use the configured port, 8004. |
| No opportunities are listed | Add records and check their active status and application deadlines. A fresh clone contains no sample data. |
| Student or coordinator page returns 403 | Check the signed-in user's profile role in Django admin. |
| API reports an invalid token | Obtain a new token and rebuild the Authorization header. |
| `DJANGO_SECRET_KEY is missing` | Create `.env` beside `manage.py` and set the required variable. |
| `TemplateDoesNotExist` | Check the template path and filename inside the relevant app's `templates` directory. |
| Git reports that this is not a repository | Change into the cloned project folder before running repository commands. |

## Project status

The repository contains the Django application and local development setup. Hosting configuration and production deployment remain future work. The development server is for local development; deployment requires a production server, appropriate host settings, HTTPS, static-file handling, and a persistent database configuration.

## Author

[Soham Nilesh Vaidya](https://github.com/SohamVaidya12)

Built as an Advanced Django and Deployment capstone project.
