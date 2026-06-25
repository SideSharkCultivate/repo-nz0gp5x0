"""Comprehensive tests for the math_utils module."""

import pytest

from src.utils.math_utils import (
    clamp,
    factorial,
    fibonacci,
    gcd,
    is_prime,
    lcm,
    mean,
    median,
)


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_positive(self):
        assert factorial(5) == 120
        assert factorial(10) == 3628800

    def test_negative(self):
        with pytest.raises(ValueError):
            factorial(-1)

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            factorial(3.5)


class TestFibonacci:
    def test_zero(self):
        assert fibonacci(0) == []

    def test_one(self):
        assert fibonacci(1) == [0]

    def test_two(self):
        assert fibonacci(2) == [0, 1]

    def test_multiple(self):
        assert fibonacci(7) == [0, 1, 1, 2, 3, 5, 8]

    def test_negative(self):
        with pytest.raises(ValueError):
            fibonacci(-1)

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            fibonacci(3.5)


class TestIsPrime:
    def test_small_primes(self):
        assert is_prime(2) is True
        assert is_prime(3) is True
        assert is_prime(5) is True
        assert is_prime(7) is True

    def test_not_prime(self):
        assert is_prime(4) is False
        assert is_prime(9) is False
        assert is_prime(15) is False

    def test_less_than_two(self):
        assert is_prime(0) is False
        assert is_prime(1) is False
        assert is_prime(-5) is False

    def test_large_prime(self):
        assert is_prime(97) is True

    def test_even_number(self):
        assert is_prime(100) is False

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_prime(3.5)


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4
        assert gcd(54, 24) == 6

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_same_number(self):
        assert gcd(5, 5) == 5

    def test_one_zero(self):
        assert gcd(0, 5) == 5
        assert gcd(5, 0) == 5

    def test_negative(self):
        assert gcd(-12, 8) == 4

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            gcd(3.5, 2)


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12
        assert lcm(3, 5) == 15

    def test_one_zero(self):
        assert lcm(0, 5) == 0
        assert lcm(5, 0) == 0

    def test_same_number(self):
        assert lcm(7, 7) == 7

    def test_coprime(self):
        assert lcm(3, 7) == 21

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            lcm(3.5, 2)


class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single(self):
        assert mean([42]) == 42.0

    def test_empty(self):
        assert mean([]) is None

    def test_floats(self):
        assert mean([1.5, 2.5]) == 2.0

    def test_negative(self):
        assert mean([-1, 0, 1]) == 0.0


class TestMedian:
    def test_odd_count(self):
        assert median([1, 3, 2]) == 2

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single(self):
        assert median([5]) == 5

    def test_empty(self):
        assert median([]) is None

    def test_unsorted(self):
        assert median([5, 1, 3]) == 3

    def test_duplicates(self):
        assert median([1, 1, 1]) == 1


class TestClamp:
    def test_within_range(self):
        assert clamp(5, 1, 10) == 5

    def test_below_min(self):
        assert clamp(-5, 0, 10) == 0

    def test_above_max(self):
        assert clamp(15, 0, 10) == 10

    def test_at_min(self):
        assert clamp(0, 0, 10) == 0

    def test_at_max(self):
        assert clamp(10, 0, 10) == 10

    def test_invalid_range(self):
        with pytest.raises(ValueError):
            clamp(5, 10, 0)
