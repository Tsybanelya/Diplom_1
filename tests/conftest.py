import pytest

from .data import TestData
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.burger import Burger

@pytest.fixture
def mock_bun():
    return Bun(TestData.name_bun, TestData.mock_bun_price)

@pytest.fixture
def mock_sauce():
    return Ingredient(
        TestData.INGREDIENT_TYPE_SAUCE,
        TestData.name_sauce,
        TestData.mock_sauce_price,
    )

@pytest.fixture
def mock_filling():
    return Ingredient(
        TestData.INGREDIENT_TYPE_FILLING,
        TestData.name_filling,
        TestData.mock_filling_price,
    )

@pytest.fixture
def empty_burger():
    return Burger()

@pytest.fixture
def full_burger(mock_bun, mock_sauce, mock_filling):
    burger = Burger()
    burger.set_buns(mock_bun)
    burger.add_ingredient(mock_sauce)
    burger.add_ingredient(mock_filling)
    return burger