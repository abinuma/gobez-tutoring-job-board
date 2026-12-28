# Gobez: Project Documentation

Gobez is a tutoring brokerage website. The company posts tutoring vacancies based on parents' requests, and tutors apply.

## Files
| File | Contents |
|---|---|
| `README.md` | Overview, decisions, assumptions, open items |
| `requirements.md` | Features, rules, pages |
| `architecture.md` | Tech stack, structure, security, deployment |
| `database.md` | Models and fields |
| `plan.md` | Build steps and commit messages for the coding agent |

## Confirmed decisions
- Two user types: one admin and many tutors. Parents have no accounts.
- Tutors sign up with email and password, or Google. Email verification and password reset are required.
- Anyone can view vacancies. Only registered tutors can act, such as applying.
- National ID verification is optional. It earns a verified badge.
- Payments are handled outside the system.
- English and Amharic, opening in English. Dark and light mode.
- Job alerts by email, Telegram and SMS.
- Django templates, HTMX, Tailwind CSS, PostgreSQL.

## Assumptions (change if wrong)
| # | Assumption |
|---|---|
| A1 | Tutors must verify their email before applying. |
| A2 | Tutors must complete their profile before applying. |
| A3 | A vacancy's sex and religion requirements block non-matching applications. |
| A4 | A tutor can have at most 5 active applications (a setting). |
| A5 | Tutors also choose subjects, grades, curricula and remote preference, so jobs can be matched. |
| A6 | A vacancy stays open until the admin closes or fills it. |
| A7 | Tutors must be 18 or older. |
| A8 | National IDs are reviewed by the admin until official Fayda access is available. |

## Open items
| Item | Needed by (plan phase) |
|---|---|
| Logo and brand colors | 3 |
| Stitch designs | 3 |
| Email provider and domain | 2 |
| SMS provider | 8 |
| Hosting (paid Render or VPS) | 10 |
| Terms and privacy text | 10 |
| Fayda partner access | After launch |
| Ethiopian calendar display | After launch |

## Legal check before launch
The system stores ID documents and religion, which are sensitive personal data. Confirm your duties under Ethiopia's Personal Data Protection Proclamation with a qualified adviser.

## Local development

Requirements: Python 3.13, Docker Desktop, and Git. Docker Compose provides PostgreSQL and Redis; no separate local database installation is needed.

```powershell
python -m pip install -e ".[dev]"
docker compose up -d
python manage.py migrate
python manage.py runserver
```

Gobez PostgreSQL is exposed on port `55432` to avoid conflicts with an existing local PostgreSQL installation. Redis is exposed on port `6379`.

Run quality checks with:

```powershell
ruff check .
ruff format --check .
pytest
```

### Setup and admin checklist

After installing dependencies, run migrations and seed local lookup data:

```powershell
python manage.py migrate
python manage.py seed_data
python manage.py createsuperuser
python manage.py create_admin_totp admin@example.com
```

Use the printed TOTP secret with an authenticator app. In production, set a real `SECRET_KEY`, database/Redis URLs, allowed hosts, OAuth credentials, notification-provider credentials, and private-storage credentials through the deployment environment.

### Authentication setup

Email verification and password reset emails are printed to the development console. Google login is wired to the Google provider; set `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET` in your local environment and register this callback URL in Google Cloud:

`http://localhost:8000/accounts/google/login/callback/`

Admin access requires TOTP MFA. After creating a staff user, provision its authenticator device once:

```powershell
python manage.py create_admin_totp admin@example.com
```

Add the printed secret to an authenticator app, then use the generated code on the admin login screen.

## Changing the documentation
Update the relevant file in the same commit as the code change: `docs: ...`.
