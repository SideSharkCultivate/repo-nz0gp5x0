"""Comprehensive tests for the validators module."""

import pytest

from src.utils.validators import (
    is_in_range,
    is_strong_password,
    is_valid_date,
    is_valid_email,
    is_valid_ipv4,
    is_valid_phone,
    is_valid_url,
)


class TestIsValidEmail:
    def test_valid_emails(self):
        assert is_valid_email("user@example.com") is True
        assert is_valid_email("user.name@example.com") is True
        assert is_valid_email("user+tag@example.co.uk") is True
        assert is_valid_email("user123@test.org") is True

    def test_invalid_emails(self):
        assert is_valid_email("") is False
        assert is_valid_email("userexample.com") is False
        assert is_valid_email("user@") is False
        assert is_valid_email("@example.com") is False
        assert is_valid_email("user@.com") is False
        assert is_valid_email("user@example") is False

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_valid_email(123)


class TestIsValidUrl:
    def test_valid_urls(self):
        assert is_valid_url("http://example.com") is True
        assert is_valid_url("https://example.com") is True
        assert is_valid_url("https://www.example.com/path") is True
        assert is_valid_url("http://sub.domain.example.com") is True

    def test_invalid_urls(self):
        assert is_valid_url("") is False
        assert is_valid_url("example.com") is False
        assert is_valid_url("ftp://example.com") is False
        assert is_valid_url("http://") is False
        assert is_valid_url("not a url") is False

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_valid_url(123)


class TestIsValidIpv4:
    def test_valid_ips(self):
        assert is_valid_ipv4("192.168.1.1") is True
        assert is_valid_ipv4("0.0.0.0") is True
        assert is_valid_ipv4("255.255.255.255") is True
        assert is_valid_ipv4("10.0.0.1") is True

    def test_invalid_ips(self):
        assert is_valid_ipv4("") is False
        assert is_valid_ipv4("256.1.1.1") is False
        assert is_valid_ipv4("1.1.1") is False
        assert is_valid_ipv4("1.1.1.1.1") is False
        assert is_valid_ipv4("01.01.01.01") is False
        assert is_valid_ipv4("abc.def.ghi.jkl") is False
        assert is_valid_ipv4("-1.0.0.0") is False

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_valid_ipv4(123)


class TestIsValidPhone:
    def test_valid_phones(self):
        assert is_valid_phone("2125551234") is True
        assert is_valid_phone("212-555-1234") is True
        assert is_valid_phone("(212) 555-1234") is True
        assert is_valid_phone("+12125551234") is True

    def test_invalid_phones(self):
        assert is_valid_phone("") is False
        assert is_valid_phone("123") is False
        assert is_valid_phone("1234567890") is False  # starts with 1
        assert is_valid_phone("0125551234") is False  # starts with 0

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_valid_phone(123)


class TestIsStrongPassword:
    def test_strong_passwords(self):
        assert is_strong_password("Abc123!@#") is True
        assert is_strong_password("P@ssw0rd!") is True
        assert is_strong_password("MyStr0ng!Pass") is True

    def test_too_short(self):
        assert is_strong_password("Ab1!") is False

    def test_no_uppercase(self):
        assert is_strong_password("abcdef1!") is False

    def test_no_lowercase(self):
        assert is_strong_password("ABCDEF1!") is False

    def test_no_digit(self):
        assert is_strong_password("Abcdefg!") is False

    def test_no_special_char(self):
        assert is_strong_password("Abcdefg1") is False

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_strong_password(123)


class TestIsValidDate:
    def test_valid_dates(self):
        assert is_valid_date("2023-01-01") is True
        assert is_valid_date("2023-12-31") is True
        assert is_valid_date("2000-02-29") is True  # leap year

    def test_invalid_dates(self):
        assert is_valid_date("") is False
        assert is_valid_date("2023-13-01") is False
        assert is_valid_date("2023-01-32") is False
        assert is_valid_date("not-a-date") is False
        assert is_valid_date("2023/01/01") is False

    def test_custom_format(self):
        assert is_valid_date("01/01/2023", "%m/%d/%Y") is True
        assert is_valid_date("2023-01-01", "%m/%d/%Y") is False

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_valid_date(123)


class TestIsInRange:
    def test_in_range(self):
        assert is_in_range(5, 1, 10) is True
        assert is_in_range(1, 1, 10) is True  # min boundary
        assert is_in_range(10, 1, 10) is True  # max boundary

    def test_out_of_range(self):
        assert is_in_range(0, 1, 10) is False
        assert is_in_range(11, 1, 10) is False

    def test_with_floats(self):
        assert is_in_range(5.5, 1.0, 10.0) is True
        assert is_in_range(0.5, 1.0, 10.0) is False

    def test_with_strings(self):
        assert is_in_range("b", "a", "z") is True
        assert is_in_range("A", "a", "z") is False
