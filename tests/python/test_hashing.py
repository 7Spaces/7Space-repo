from pykit.hashing import sha256_hex, sign_hmac_sha256, verify_hmac_sha256


def test_sha256_hex():
    assert sha256_hex("hello") == "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"


def test_hmac_sign_and_verify():
    sig = sign_hmac_sha256("s3cr3t", "payload")
    assert verify_hmac_sha256("s3cr3t", "payload", sig) is True
    assert verify_hmac_sha256("wrong", "payload", sig) is False
