from src.recipes import load_recipes
from src.shop import get_shop_list_by_dishes
from src.merger import merge_files_by_linecount

def main():
    cook_book = load_recipes('recipes.txt')
    print("Рецепты загружены:", list(cook_book.keys()))

    print("\nСписок покупок на 2 персоны (Запеченный картофель + Омлет):")
    shop = get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2, cook_book)
    for name, data in shop.items():
        print(f"{name}: {data}")



if __name__ == '__main__':
    main()

