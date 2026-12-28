from django.conf import settings

try:
    import httpx
except ImportError:  # pragma: no cover - dependency is installed in deployment
    httpx = None

MAX_SMS_ATTEMPTS = 3


class SMSDeliveryError(RuntimeError):
    pass


class SMSChannel:
    def __init__(self, *, max_attempts=MAX_SMS_ATTEMPTS):
        self.max_attempts = max_attempts

    def send(self, *, phone, message):
        last_error = None
        for _ in range(self.max_attempts):
            try:
                self._send_once(phone=phone, message=message)
                return True
            except Exception as exc:  # pragma: no cover - provider-specific failures
                last_error = exc
        raise SMSDeliveryError("SMS delivery failed after the retry limit.") from last_error

    def _send_once(self, *, phone, message):
        if httpx is None:
            raise SMSDeliveryError("The HTTP client dependency is not installed.")
        response = httpx.post(
            settings.SMS_API_URL,
            headers={"Authorization": f"Bearer {settings.SMS_API_KEY}"},
            json={"to": phone, "message": message},
            timeout=10,
        )
        response.raise_for_status()
