import random
import string

def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))

def generate_user_data():
    #Генерирует уникальные email, password, name, first_name, last_name 
    unique_suffix = generate_random_string(8)
    return {
        "email": f"user_{unique_suffix}@test.com",
        "password": generate_random_string(8),
        "username": f"user_{unique_suffix}",
        "first_name": f"FirstName_{unique_suffix}",
        "last_name": f"LastName_{unique_suffix}"
    }


def generate_recipe_data():
    unique = generate_random_string(5)
    return {
        "name": f"Тестовый рецепт {unique}",
        "ingredients": "мука",
        "ingredients_amount": "100",
        "cooking_time": 30,
        "recipe_description": "Смешать все ингредиенты. Выпекать 30 минут."
    }