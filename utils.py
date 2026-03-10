import hashlib

def mask_pii(data: str) -> str:
    """Hashes sensitive data so it is safe to print or log."""
    return hashlib.sha256(data.encode()).hexdigest()