from allauth.account.adapter import DefaultAccountAdapter


class AccountAdapter(DefaultAccountAdapter):
    """Keep account URLs and email subjects centralized for the Gobez app."""

    def get_email_confirmation_url(self, request, emailconfirmation):
        return super().get_email_confirmation_url(request, emailconfirmation)

    def format_email_subject(self, subject):
        return f"Gobez | {subject}"
