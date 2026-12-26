# Architecture

A server-rendered Django application in one repository.

## Tech stack
| Part | Choice |
|---|---|
| Language / framework | Python 3.13, Django 5.2 LTS |
| Database | PostgreSQL |
| Frontend | Django templates, HTMX 2, Alpine.js |
| Styling | Tailwind CSS 4 via `django-tailwind-cli` |
| Auth | `django-allauth` (email, Google, verification, reset, admin MFA, rate limits) |
| Background jobs | Celery with Redis |
| Email | `django-anymail` with an API-based provider |
| Telegram / SMS | Bot API / local provider, over `httpx` |
| Private files | `django-storages` with S3-compatible storage |
| Static files | WhiteNoise |
| Server | Gunicorn |
| Tests / lint | pytest, pytest-django, Ruff |
| Local services | Docker Compose |

Django 5.2 is supported until April 2028. Plan an upgrade to the next LTS before then.

## Structure
```
gobez/
├── manage.py
├── pyproject.toml
├── README.md
├── .env.example
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── .github/workflows/ci.yml
├── docs/                  README, requirements, architecture, database, plan (.md)
├── config/
│   ├── __init__.py  urls.py  wsgi.py  asgi.py  celery.py
│   └── settings/          __init__.py  base.py  dev.py  prod.py  test.py
├── apps/
│   ├── __init__.py
│   ├── core/              public pages, shared code
│   │   ├── models.py  views.py  urls.py  admin.py  context_processors.py
│   │   └── management/commands/seed_data.py
│   ├── accounts/          user model and auth
│   │   └── models.py  managers.py  adapters.py  forms.py  admin.py
│   ├── tutors/            profile and ID verification
│   │   └── models.py  forms.py  views.py  urls.py  services.py  admin.py  storage.py
│   ├── vacancies/
│   │   └── models.py  views.py  urls.py  filters.py  services.py  admin.py
│   ├── applications/
│   │   └── models.py  views.py  urls.py  services.py  admin.py
│   └── notifications/
│       ├── models.py  forms.py  views.py  urls.py  admin.py
│       ├── matching.py  tasks.py
│       └── channels/      __init__.py  base.py  email.py  telegram.py  sms.py
├── templates/
│   ├── base.html  403.html  404.html  500.html
│   ├── partials/          header, footer, messages, language_switch,
│   │                      theme_toggle, pagination, verified_badge (.html)
│   ├── core/              home, about, how_it_works, faq, contact, terms, privacy
│   ├── account/           allauth overrides: login, signup, email, password pages
│   ├── tutors/            dashboard, profile_form, verification
│   ├── vacancies/         list, detail, _results, _card
│   ├── applications/      my_list, _apply_button
│   ├── notifications/     settings
│   └── emails/            job_alert, application_status (.txt and .html)
├── static/
│   ├── src/input.css
│   ├── js/                theme.js, app.js, vendor/ (htmx, alpine)
│   ├── fonts/             Amharic font
│   └── img/
├── locale/am/LC_MESSAGES/ django.po
└── tests/
    ├── conftest.py  factories.py
    └── test_accounts, test_tutors, test_vacancies, test_applications,
        test_notifications, test_pages (.py)
```
Each app also has `__init__.py`, `apps.py` and `migrations/`.

## Code rules
- Business logic goes in `services.py` and `matching.py`, not in views or templates.
- Views check permissions on the server.
- HTMX partial templates start with `_`.
- All user-facing text uses `gettext` / `{% translate %}`.
- Sending messages happens only in Celery tasks.

## Security
- HTTPS, secure cookies, CSRF protection, `DEBUG=False` in production.
- Secrets only in environment variables.
- ID documents and CVs in private storage, served only to their owner or the admin.
- Uploads: JPG, PNG or PDF, 5 MB maximum, content type checked, random file names.
- Encrypt the national ID number.
- The Django admin login goes through allauth so MFA cannot be skipped.

## Environment variables
`SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `DATABASE_URL`, `REDIS_URL`,
`FIELD_ENCRYPTION_KEY`, `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `EMAIL_API_KEY`,
`DEFAULT_FROM_EMAIL`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_WEBHOOK_SECRET`, `SMS_API_KEY`,
`S3_BUCKET`, `S3_ENDPOINT`, `S3_ACCESS_KEY`, `S3_SECRET_KEY`

## Deployment
Web process, Celery worker, PostgreSQL, Redis and private file storage. Run `tailwind build`, `collectstatic`, `compilemessages` and `migrate` on each release. Back up the database daily and test a restore.
