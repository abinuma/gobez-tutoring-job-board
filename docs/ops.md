# Production operations runbook

## Backups

Configure a daily PostgreSQL backup that is encrypted, retained according to the legal retention policy, and stored separately from the primary database. Keep Redis disposable; the database and private-file storage are the sources that require recovery protection.

## Restore test

At least once before launch and regularly afterward, restore the latest backup into an isolated environment, run migrations, verify tutor privacy boundaries, and exercise the sign-up, application, and admin-review journey.

## Error monitoring

Connect the production error-monitoring service through environment variables before launch. Do not put provider DSNs or API keys in the repository. Verify that a handled test error reaches the service without exposing ID documents, passwords, or tokens.
