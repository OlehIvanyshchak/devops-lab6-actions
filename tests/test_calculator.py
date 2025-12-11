"""
Тести для модуля калькулятора.
Лабораторна робота №5 - GitLab CI/CD
Студент: Іванищак Олег, ІПЗ-42
"""

import pytest
import sys
import os

# Додаємо шлях до app модуля
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.calculator import Calculator


class TestCalculator:
    """Тести для класу Calculator."""

    @pytest.fixture
    def calc(self):
        """Фікстура для створення екземпляра калькулятора."""
        return Calculator()

    # ===== Тести додавання =====
    def test_add_positive_numbers(self, calc):
        """Тест додавання позитивних чисел."""
        assert calc.add(2, 3) == 5

    def test_add_negative_numbers(self, calc):
        """Тест додавання від'ємних чисел."""
        assert calc.add(-2, -3) == -5

    def test_add_mixed_numbers(self, calc):
        """Тест додавання змішаних чисел."""
        assert calc.add(-2, 5) == 3

    def test_add_zero(self, calc):
        """Тест додавання з нулем."""
        assert calc.add(5, 0) == 5

    # ===== Тести віднімання =====
    def test_subtract_positive_numbers(self, calc):
        """Тест віднімання позитивних чисел."""
        assert calc.subtract(5, 3) == 2

    def test_subtract_negative_result(self, calc):
        """Тест віднімання з від'ємним результатом."""
        assert calc.subtract(3, 5) == -2

    # ===== Тести множення =====
    def test_multiply_positive_numbers(self, calc):
        """Тест множення позитивних чисел."""
        assert calc.multiply(4, 3) == 12

    def test_multiply_by_zero(self, calc):
        """Тест множення на нуль."""
        assert calc.multiply(5, 0) == 0

    def test_multiply_negative_numbers(self, calc):
        """Тест множення від'ємних чисел."""
        assert calc.multiply(-2, -3) == 6

    # ===== Тести ділення =====
    def test_divide_positive_numbers(self, calc):
        """Тест ділення позитивних чисел."""
        assert calc.divide(10, 2) == 5

    def test_divide_by_zero(self, calc):
        """Тест ділення на нуль."""
        with pytest.raises(ValueError, match="Ділення на нуль"):
            calc.divide(10, 0)

    def test_divide_float_result(self, calc):
        """Тест ділення з дробовим результатом."""
        assert calc.divide(7, 2) == 3.5

    # ===== Тести піднесення до степеня =====
    def test_power_positive(self, calc):
        """Тест піднесення до степеня."""
        assert calc.power(2, 3) == 8

    def test_power_zero_exponent(self, calc):
        """Тест піднесення до нульового степеня."""
        assert calc.power(5, 0) == 1

    def test_power_negative_exponent(self, calc):
        """Тест піднесення до від'ємного степеня."""
        assert calc.power(2, -1) == 0.5

    # ===== Тести остачі від ділення =====
    def test_modulo_positive(self, calc):
        """Тест остачі від ділення."""
        assert calc.modulo(10, 3) == 1

    def test_modulo_by_zero(self, calc):
        """Тест остачі від ділення на нуль."""
        with pytest.raises(ValueError, match="Ділення на нуль"):
            calc.modulo(10, 0)

    def test_modulo_no_remainder(self, calc):
        """Тест остачі без залишку."""
        assert calc.modulo(10, 5) == 0

