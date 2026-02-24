import pytest
from phone import Phone


def test_get_full_name():
    phone = Phone("Nokia", "3310", 5000, "Серый", 16, True)
    assert phone.get_full_name() == "Nokia 3310"


def test_apply_discount():
    phone = Phone("TestBrand", "ModelX", 10000, "Черный", 64, True)
    phone.apply_discount(10)
    assert phone.price == 9000

    with pytest.raises(ValueError):
        phone.apply_discount(-5)
    with pytest.raises(ValueError):
        phone.apply_discount(150)


def test_check_availability():
    phone = Phone("TestBrand", "ModelX", 10000, "Черный", 64, True)
    assert phone.check_availability() == "В наличии"

    phone.is_in_stock = False
    assert phone.check_availability() == "Нет в наличии"


def test_str():
    phone = Phone("TestBrand", "ModelX", 10000, "Черный", 64, True)
    s = str(phone)
    assert "TestBrand ModelX" in s
    assert "10000.00" in s
    assert "В наличии" in s
    