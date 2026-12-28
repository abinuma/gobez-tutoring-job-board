# Build Plan

## Instructions for the coding agent
1. Read all files in `docs/` first.
2. Do one task at a time, in order. Tick it when done.
3. Before each commit, run `ruff check .`, `ruff format --check .` and `pytest`.
4. Make one commit per task, using the message given.
5. Never commit secrets or real personal data.
6. If something is unclear or conflicts with the docs, ask. Do not guess.
7. Stop at the end of each phase for review.

**Commit format (Conventional Commits):** `type(scope): short description`
Types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`, `ci`, `perf`.
Example fix: `fix(applications): block applying to a closed vacancy`

## Phase 1: Setup
- [ ] Project skeleton, split settings, `.env.example`, `.gitignore`, docs — `chore: initialize django project`
- [ ] Docker Compose for PostgreSQL and Redis — `chore(dev): add docker compose services`
- [ ] Ruff, pytest, CI workflow — `ci: add lint and test workflow`
- [ ] Custom email user model, then first migration — `feat(accounts): add custom user model with email login`

**Done when:** the app runs locally and CI passes.

## Phase 2: Authentication
- [ ] allauth signup, login, logout — `feat(auth): add email signup and login`
- [ ] Mandatory email verification — `feat(auth): require email verification`
- [ ] Password reset — `feat(auth): add forgot password flow`
- [ ] Google login, without duplicate accounts for one email — `feat(auth): add continue with google`
- [ ] Admin MFA and protected admin login — `feat(auth): require mfa for admin`
- [ ] Auth tests — `test(auth): cover signup verification and reset`

**Done when:** all auth flows work, with emails printed to the console in development.

## Phase 3: Layout and design
Needs logo, colors and Stitch designs. If missing, use neutral placeholders.
- [x] Tailwind, base template, header, footer — `feat(ui): add base layout`
- [x] Dark and light mode without flash on load — `feat(ui): add theme toggle`
- [x] Language switch and Amharic font — `feat(i18n): add english and amharic switching`
- [x] Public pages — `feat(core): add public pages`

## Phase 4: Tutor profile
- [x] Subject, area, grade models and seed command — `feat(core): add lookup data`
- [x] Profile model, form, completeness check — `feat(tutors): add tutor profile`
- [x] Private file storage and upload validation — `feat(tutors): add secure document uploads`
- [ ] ID submission and admin review — `feat(tutors): add national id verification`
- [x] Verified badge — `feat(tutors): show verified badge`

**Done when:** one tutor cannot open another tutor's files.

## Phase 5: Vacancies
- [x] Model and admin posting — `feat(vacancies): add vacancy model and admin`
- [x] Public list and detail — `feat(vacancies): add public vacancy pages`
- [ ] HTMX filters and pagination — `feat(vacancies): add filtering and pagination`

**Done when:** drafts and private notes are never visible publicly.

## Phase 6: Applications
- [ ] Apply and withdraw with all rules — `feat(applications): add apply and withdraw`
- [ ] Tutor dashboard — `feat(applications): add application tracking`
- [ ] Admin shortlist, hire, reject, reopen — `feat(applications): add admin review actions`
- [ ] Rule and permission tests — `test(applications): cover eligibility rules`

## Phase 7: Matching and email alerts
- [ ] Celery setup — `chore(jobs): configure celery`
- [ ] Matching rules with tests — `feat(notifications): add job matching`
- [ ] Preferences and email alerts, no duplicates — `feat(notifications): send email job alerts`
- [ ] Status change emails — `feat(notifications): email application updates`

## Phase 8: Telegram and SMS
- [ ] Bot linking with one-time token and secured webhook — `feat(notifications): add telegram alerts`
- [ ] SMS channel with retry limit — `feat(notifications): add sms alerts`

## Phase 9: Quality
- [ ] Complete Amharic translation (have a fluent speaker review) — `feat(i18n): complete amharic translations`
- [ ] Query, image and caching improvements — `perf: optimize pages for slow networks`
- [ ] Security settings; `manage.py check --deploy` — `chore(security): harden production settings`
- [ ] Phone, dark mode and accessibility fixes — `fix(ui): resolve responsive and accessibility issues`

## Phase 10: Launch
- [ ] Production Dockerfile and release steps — `chore(deploy): add production configuration`
- [ ] Terms, privacy and consent — `docs(legal): add terms and privacy content`
- [ ] Backups, error monitoring, restore test — `chore(ops): add backups and monitoring`
- [ ] Setup and admin instructions in root README — `docs: add setup and admin guide`

**Done when:** a full journey works on staging: sign up, verify, post vacancy, receive alert, apply, hire.
