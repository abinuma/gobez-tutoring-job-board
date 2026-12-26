# Database

All models have `created_at` and `updated_at`.

## accounts.User
Custom model; set before the first migration.
`email` (unique, login), `password`, `is_active`, `is_staff`, `is_superuser`, `preferred_language` (en/am).
Admin = `is_staff`; every other user is a tutor. No username.

## core
- **Subject:** `name_en`, `name_am`, `is_active`
- **Area:** `name_en`, `name_am`, `city`, `is_active`
- **GradeLevel:** `name_en`, `name_am`, `order`

## tutors
**TutorProfile** (one per user)
`user`, `full_name`, `birth_date`, `phone`, `sex`, `religion`, `area`, `education_level`,
`field_of_study`, `institution`, `experience_years`, `experience_details`,
`subjects` (M2M), `grade_levels` (M2M), `curricula`, `accepts_remote`, `photo`, `cv`,
`religion_consent_at`

**IDVerification** (many per tutor, latest counts)
`tutor`, `id_number` (encrypted), `front_image`, `back_image`, `status`, `rejection_reason`, `reviewed_at`

The verified badge is derived from an approved record.

## vacancies.Vacancy
`title_en`, `title_am`, `description_en`, `description_am`, `pay_type`, `pay_amount`, `negotiable`,
`required_sex`, `required_religion` (blank = any), `grade_level`, `curriculum`, `mode`,
`area` (blank if remote), `start_date`, `subjects` (M2M), `days_per_week`, `hours_per_day`,
`status`, `published_at`, `private_note` (admin only)

## applications.Application
`vacancy`, `tutor`, `message`, `status`, `status_changed_at`
Unique: (`vacancy`, `tutor`).

## notifications
- **AlertPreference:** `tutor`, `email_on`, `telegram_on`, `sms_on`, `telegram_chat_id`, `telegram_link_token`
- **NotificationLog:** `tutor`, `vacancy`, `channel`, `status`, `error`, `sent_at`
  Unique: (`tutor`, `vacancy`, `channel`).

## Choices
| Field | Values |
|---|---|
| sex | male, female (`required_sex` also any) |
| religion | orthodox, muslim, protestant, catholic, other |
| education_level | student, diploma, degree, masters, phd |
| curriculum | local, international |
| mode | in_person, remote |
| pay_type | hourly, monthly |
| vacancy status | draft, open, filled, closed |
| application status | submitted, shortlisted, hired, rejected, withdrawn |
| verification status | pending, approved, rejected |

## Indexes
Vacancy: (`status`, `published_at`), `grade_level`, `curriculum`, `area`, `mode`.
Application: `status`.
