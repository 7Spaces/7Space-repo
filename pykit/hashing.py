import hashlib
import hmac


def sha256_hex(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sign_hmac_sha256(secret: str, payload: str) -> str:
    return hmac.new(
        secret.encode("utf-8"),
        payload.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()


def verify_hmac_sha256(secret: str, payload: str, signature: str) -> bool:
    expected = sign_hmac_sha256(secret, payload)
    return hmac.compare_digest(expected, signature)
