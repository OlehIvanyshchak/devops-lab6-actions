"""
Головний модуль додатку.
Лабораторна робота №5 - GitLab CI/CD
Студент: Іванищак Олег, ІПЗ-42
"""

from calculator import Calculator


def main():
    """Головна функція."""
    calc = Calculator()

    print("=" * 40)
    print("  Calculator - DevOps Lab 5")
    print("  Студент: Іванищак Олег, ІПЗ-42")
    print("=" * 40)

    # Демонстрація операцій
    a, b = 10, 3

    print(f"\nОперації з числами {a} та {b}:")
    print(f"  Додавання: {a} + {b} = {calc.add(a, b)}")
    print(f"  Віднімання: {a} - {b} = {calc.subtract(a, b)}")
    print(f"  Множення: {a} * {b} = {calc.multiply(a, b)}")
    print(f"  Ділення: {a} / {b} = {calc.divide(a, b):.2f}")
    print(f"  Степінь: {a} ^ {b} = {calc.power(a, b)}")
    print(f"  Остача: {a} % {b} = {calc.modulo(a, b)}")


if __name__ == "__main__":
    main()
