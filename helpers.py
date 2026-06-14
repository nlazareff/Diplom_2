import random
from faker import Faker

from data import TestDataIngredients


fake = Faker('ru_RU')

def generate_random_user_data():
    return {
        "email": f"{fake.email()}",
        "password": f"{fake.password(length=10)}",
        "name": f"{fake.name()}"
    }

def generate_random_order_data():
    ingredients = [
        random.choice(TestDataIngredients.BUNS),
        *random.sample(TestDataIngredients.SAUCES, random.randint(1, 2)),
        *random.sample(TestDataIngredients.FILLINGS, random.randint(1, 2))
    ]

    return {"ingredients": ingredients}
