import base64
import hashlib
import hmac

from django.conf import settings


def _key():
    configured_key = getattr(settings, "FIELD_ENCRYPTION_KEY", "") or settings.SECRET_KEY
    return hashlib.sha256(configured_key.encode()).digest()


def encrypt_value(value):
    nonce = hashlib.sha256(f"{settings.SECRET_KEY}:{value}".encode()).digest()[:16]
    plaintext = value.encode()
    ciphertext = _xor_stream(plaintext, nonce)
    tag = hmac.new(_key(), nonce + ciphertext, hashlib.sha256).digest()
    return base64.urlsafe_b64encode(nonce + tag + ciphertext)


def decrypt_value(value):
    decoded = base64.urlsafe_b64decode(bytes(value))
    nonce, tag, ciphertext = decoded[:16], decoded[16:48], decoded[48:]
    expected_tag = hmac.new(_key(), nonce + ciphertext, hashlib.sha256).digest()
    if not hmac.compare_digest(tag, expected_tag):
        raise ValueError("Encrypted value failed integrity verification.")
    return _xor_stream(ciphertext, nonce).decode()


def _xor_stream(value, nonce):
    output = bytearray()
    counter = 0
    while len(output) < len(value):
        block = hmac.new(_key(), nonce + counter.to_bytes(4, "big"), hashlib.sha256).digest()
        output.extend(block)
        counter += 1
    return bytes(left ^ right for left, right in zip(value, output))
