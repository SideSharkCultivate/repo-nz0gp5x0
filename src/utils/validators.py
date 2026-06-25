"""Validation utility functions."""

import re
from typing import Any


def is_valid_email(email: str) -> bool:
    """Validate an email address format."""
    if not isinstance(email, str):
        raise TypeError("Input must be a string")
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Validate a URL format."""
    if not isinstance(url, str):
        raise TypeError("Input must be a string")
    pattern = r"^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/.*)?$"
    return bool(re.match(pattern, url))


def is_valid_ipv4(ip: str) -> bool:
    """Validate an IPv4 address."""
    if not isinstance(ip, str):
        raise TypeError("Input must be a string")
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
            if part != str(num):
                return False
        except ValueError:
            return False
    return True


def is_valid_phone(phone: str) -> bool:
    """Validate a US phone number format."""
    if not isinstance(phone, str):
        raise TypeError("Input must be a string")
    cleaned = re.sub(r"[\s\-\(\)]", "", phone)
    pattern = r"^(\+1)?[2-9]\d{9}$"
    return bool(re.match(pattern, cleaned))


def is_strong_password(password: str) -> bool:
    """Check if a password meets strength requirements.

    Requirements:
    - At least 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    - At least one special character
    """
    if not isinstance(password, str):
        raise TypeError("Input must be a string")
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def is_valid_date(date_str: str, fmt: str = "%Y-%m-%d") -> bool:
    """Validate a date string against a format."""
    if not isinstance(date_str, str):
        raise TypeError("Input must be a string")
    from datetime import datetime

    try:
        datetime.strptime(date_str, fmt)
        return True
    except ValueError:
        return False


def is_in_range(value: Any, min_val: Any, max_val: Any) -> bool:
    """Check if a value is within a given range (inclusive)."""
    return min_val <= value <= max_val
