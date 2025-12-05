from src.recipes import load_recipes

def test_load_recipes():
    cook_book = load_recipes('recipes.txt')
    assert 'Омлет' in cook_book
    assert len(cook_book['Омлет']) == 3
