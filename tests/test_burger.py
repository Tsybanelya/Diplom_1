import pytest
from praktikum.burger import Burger
from .data import TestData
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

class TestBurger:

    def test_set_buns_sets_bun(self, empty_burger, mock_bun):
        empty_burger.set_buns(mock_bun)
        assert empty_burger.bun is mock_bun

    def test_add_ingredient_adds_to_list(self, empty_burger, mock_sauce):
        empty_burger.add_ingredient(mock_sauce)
        assert len(empty_burger.ingredients) == 1
        assert empty_burger.ingredients[0].get_name() == TestData.name_sauce

    @pytest.mark.parametrize("index_to_delete", [0, 1, -1])
    def test_remove_ingredient_by_valid_index(self, full_burger, index_to_delete):

        original_length = len(full_burger.ingredients)
        full_burger.remove_ingredient(index_to_delete)
        assert len(full_burger.ingredients) == original_length - 1

    def test_remove_ingredient_with_invalid_index_raises(self, full_burger):
        invalid_index = len(full_burger.ingredients)  
        with pytest.raises(IndexError):
            full_burger.remove_ingredient(invalid_index)

    @pytest.mark.parametrize(
        "initial_names, index, new_index, expected_order",
        [
            (["A", "B", "C"], 0, 2, ["B", "C", "A"]),
            (["A", "B", "C"], 2, 0, ["C", "A", "B"]),
            (["A", "B", "C"], 1, 2, ["A", "C", "B"]),
        ],
    )
    def test_move_ingredient_parametrized(self, mock_bun, initial_names, index, new_index, expected_order):
        burger = Burger()
        burger.set_buns(mock_bun)

        
        from praktikum.ingredient import Ingredient
        from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING

        burger.ingredients = [
            Ingredient(INGREDIENT_TYPE_FILLING, name, 10) for name in initial_names
        ]

        burger.move_ingredient(index, new_index)

        result_order = [ing.get_name() for ing in burger.ingredients]
        assert result_order == expected_order

    def test_move_ingredient_changes_order_for_full_burger(self, full_burger):
        old_order = [ing.get_name() for ing in full_burger.ingredients]
        
        assert old_order == [TestData.name_sauce, TestData.name_filling]

        full_burger.move_ingredient(0, 1)
        new_order = [ing.get_name() for ing in full_burger.ingredients]

        assert new_order == [TestData.name_filling, TestData.name_sauce]

   
    def test_get_price_empty_burger_is_zero(self, empty_burger):
   
        assert empty_burger.get_price() == 0.0

    def test_get_price_full_burger(self, full_burger):
  
        expected_price = TestData.burger_price
        actual_price = full_burger.get_price()
        assert actual_price == expected_price

    def test_get_receipt_contains_all_parts(self, full_burger):
        receipt_text = full_burger.get_receipt()
        assert TestData.name_bun in receipt_text
        assert TestData.name_sauce in receipt_text
        assert TestData.name_filling in receipt_text
        assert str(TestData.burger_price) in receipt_text

    def get_receipt(self) -> str:
        lines = []


        if self.bun is not None:
            lines.append(f"(==== {self.bun.get_name()} ====)")

    
        for ingredient in self.ingredients:
            if ingredient.get_type() == INGREDIENT_TYPE_SAUCE:
                lines.append(f"= sauce {ingredient.get_name()} =")
            elif ingredient.get_type() == INGREDIENT_TYPE_FILLING:
                lines.append(f"= filling {ingredient.get_name()} =")
            else:
        
                lines.append(f"= {ingredient.get_name()} =")


        if self.bun is not None:
            lines.append(f"(==== {self.bun.get_name()} ====)")


        lines.append(f"Price: {float(self.get_price())}")


        return "\n".join(lines)