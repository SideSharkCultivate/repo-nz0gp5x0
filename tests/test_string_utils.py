"""Comprehensive tests for the string_utils module."""

import pytest

from src.utils.string_utils import (
    camel_to_snake,
    capitalize_words,
    count_vowels,
    is_palindrome,
    reverse_string,
    snake_to_camel,
    truncate,
)


class TestReverseString:
    def test_basic(self):
        assert reverse_string("hello") == "olleh"

    def test_empty(self):
        assert reverse_string("") == ""

    def test_single_char(self):
        assert reverse_string("a") == "a"

    def test_palindrome(self):
        assert reverse_string("racecar") == "racecar"

    def test_with_spaces(self):
        assert reverse_string("hello world") == "dlrow olleh"

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            reverse_string(123)


class TestIsPalindrome:
    def test_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_case_insensitive(self):
        assert is_palindrome("RaceCar") is True

    def test_with_spaces(self):
        assert is_palindrome("nurses run") is True

    def test_empty(self):
        assert is_palindrome("") is True

    def test_single_char(self):
        assert is_palindrome("a") is True

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_palindrome(123)


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hello", 10) == "hello"

    def test_truncation_with_suffix(self):
        assert truncate("hello world", 8) == "hello..."

    def test_custom_suffix(self):
        assert truncate("hello world", 8, "~") == "hello w~"

    def test_max_length_equals_suffix_length(self):
        assert truncate("hello world", 3) == "hel"

    def test_max_length_zero(self):
        assert truncate("hello", 0) == ""

    def test_empty_string(self):
        assert truncate("", 5) == ""

    def test_negative_max_length(self):
        with pytest.raises(ValueError):
            truncate("hello", -1)

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            truncate(123, 5)


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_all_lowercase(self):
        assert capitalize_words("the quick brown fox") == "The Quick Brown Fox"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_empty(self):
        assert capitalize_words("") == ""

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            capitalize_words(123)


class TestCountVowels:
    def test_basic(self):
        assert count_vowels("hello") == 2

    def test_no_vowels(self):
        assert count_vowels("rhythm") == 0

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_case_insensitive(self):
        assert count_vowels("AEIOU") == 5

    def test_empty(self):
        assert count_vowels("") == 0

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            count_vowels(123)


class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_multiple_words(self):
        assert snake_to_camel("my_variable_name") == "myVariableName"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"

    def test_empty(self):
        assert snake_to_camel("") == ""

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            snake_to_camel(123)


class TestCamelToSnake:
    def test_basic(self):
        assert camel_to_snake("helloWorld") == "hello_world"

    def test_multiple_words(self):
        assert camel_to_snake("myVariableName") == "my_variable_name"

    def test_single_word(self):
        assert camel_to_snake("hello") == "hello"

    def test_starts_with_upper(self):
        assert camel_to_snake("HelloWorld") == "hello_world"

    def test_empty(self):
        assert camel_to_snake("") == ""

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            camel_to_snake(123)
