import pytest
from src.shop import Shop, mul


def test_add_product():
    shop = Shop()
    shop.add_product("Phone", 100, 5)
    assert shop.get_product("Phone")["quantity"] == 5


def test_add_empty_product():
    shop = Shop()
    with pytest.raises(ValueError):
        shop.add_product("", 100, 5)


def test_add_negative_price():
    shop = Shop()
    with pytest.raises(ValueError):
        shop.add_product("Phone", -10, 5)


def test_add_negative_quantity():
    shop = Shop()
    with pytest.raises(ValueError):
        shop.add_product("Phone", 100, -5)


def test_get_product():
    shop = Shop()
    shop.add_product("Phone", 100, 5)
    assert shop.get_product("Phone")["price"] == 100


def test_get_missing_product():
    shop = Shop()
    with pytest.raises(ValueError):
        shop.get_product("Phone")


def test_sell_product():
    shop = Shop()
    shop.add_product("Phone", 100, 5)
    result = shop.sell_product("Phone", 2)
    assert result == 200
    assert shop.get_product("Phone")["quantity"] == 3


def test_sell_too_many_products():
    shop = Shop()
    shop.add_product("Phone", 100, 2)
    with pytest.raises(ValueError):
        shop.sell_product("Phone", 5)


def test_return_product():
    shop = Shop()
    shop.add_product("Phone", 100, 5)
    shop.return_product("Phone", 2)
    assert shop.get_product("Phone")["quantity"] == 7


def test_total_value():
    shop = Shop()
    shop.add_product("Phone", 100, 2)
    shop.add_product("Laptop", 500, 1)
    assert shop.get_total_value() == 700


def test_mul():
    assert mul(5, 4) == 20
