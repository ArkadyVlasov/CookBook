from src.recipes import load_recipes
from src.shop import get_shop_list_by_dishes

def test_get_shop_list_by_dishes():
    cook_book = load_recipes('recipes.txt')
    shop = get_shop_list_by_dishes(['Омлет'], 2, cook_book)
    assert shop['Яйцо']['quantity'] == 4
    assert shop['Молоко']['quantity'] == 200
