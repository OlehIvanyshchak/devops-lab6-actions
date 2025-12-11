"""
Модуль калькулятора.
Лабораторна робота №5 - GitLab CI/CD
Студент: Іванищак Олег, ІПЗ-42
"""


class Calculator:
    """Простий калькулятор з базовими операціями."""

    def add(self, a: float, b: float) -> float:
        """Додавання двох чисел."""
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """Віднімання двох чисел."""
        return a - b

    def multiply(self, a: float, b: float) -> float:
        """Множення двох чисел."""
        return a * b

    def divide(self, a: float, b: float) -> float:
        """Ділення двох чисел."""
        if b == 0:
            raise ValueError("Ділення на нуль неможливе!")
        return a / b

    def power(self, base: float, exponent: float) -> float:
        """Піднесення до степеня."""
        return base ** exponent

    def modulo(self, a: float, b: float) -> float:
        """Остача від ділення."""
        if b == 0:
            raise ValueError("Ділення на нуль неможливе!")
        return a % b
