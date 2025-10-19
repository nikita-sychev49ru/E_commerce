import pytest

from src.product import LawnGrass, Product, Smartphone


def test_print_mixin1(capsys: pytest.CaptureFixture[str]) -> None:
    """Тест для класса PrintMixin - вызов с Product"""

    Product(name="Nokia", description="Connecting people", price=99.99, quantity=1)
    captured = capsys.readouterr()
    assert "Product('Nokia', 'Connecting people', 99.99, 1)\n" in captured.out


def test_print_mixin2(capsys: pytest.CaptureFixture[str]) -> None:
    """Тест для класса PrintMixin - вызов с Smartphone"""

    Smartphone("Nokia", "Connecting people", 99.99, 1, 50.50, "3310", 16, "черный")
    captured = capsys.readouterr()
    assert "Smartphone('Nokia', 'Connecting people', 99.99, 1)\n" in captured.out


def test_print_mixin3(capsys: pytest.CaptureFixture[str]) -> None:
    """Тест для класса PrintMixin - вызов с LawnGrass"""

    LawnGrass("Газонная трава", "Элитная трава для газона", 500.0, 20, "Россия", "7 дней", "Зеленый")
    captured = capsys.readouterr()
    assert "LawnGrass('Газонная трава', 'Элитная трава для газона', 500.0, 20)\n" in captured.out
