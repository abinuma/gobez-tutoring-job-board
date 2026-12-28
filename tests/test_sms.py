import pytest

from apps.notifications.channels.sms import SMSChannel, SMSDeliveryError


def test_sms_retries_then_succeeds():
    channel = SMSChannel(max_attempts=3)
    calls = []

    def send_once(**kwargs):
        calls.append(kwargs)
        if len(calls) < 3:
            raise RuntimeError("temporary failure")

    channel._send_once = send_once

    assert channel.send(phone="0911000000", message="Hello") is True
    assert len(calls) == 3


def test_sms_stops_after_retry_limit():
    channel = SMSChannel(max_attempts=3)
    channel._send_once = lambda **kwargs: (_ for _ in ()).throw(RuntimeError("down"))

    with pytest.raises(SMSDeliveryError, match="retry limit"):
        channel.send(phone="0911000000", message="Hello")
