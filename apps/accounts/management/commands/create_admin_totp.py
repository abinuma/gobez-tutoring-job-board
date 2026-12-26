import base64
import secrets

from django.core.management.base import BaseCommand, CommandError
from django_otp.plugins.otp_totp.models import TOTPDevice

from apps.accounts.models import User


class Command(BaseCommand):
    help = "Provision a TOTP device for a Gobez staff user."

    def add_arguments(self, parser):
        parser.add_argument("email")

    def handle(self, *args, **options):
        email = options["email"]
        try:
            user = User.objects.get(email__iexact=email, is_staff=True, is_active=True)
        except User.DoesNotExist as exc:
            raise CommandError("Active staff user not found for that email") from exc

        key = base64.b32encode(secrets.token_bytes(20)).decode("ascii").rstrip("=")
        device = TOTPDevice.objects.create(
            user=user,
            name="primary",
            confirmed=True,
            key=key,
        )
        uri = (
            f"otpauth://totp/Gobez:{user.email}?secret={device.key}"
            f"&issuer=Gobez&algorithm=SHA1&digits=6&period=30"
        )
        self.stdout.write(self.style.SUCCESS("TOTP device created."))
        self.stdout.write(f"Add this secret to an authenticator app: {device.key}")
        self.stdout.write(f"OTP URI: {uri}")
