class TestDataIngredients:

    BUNS = ["61c0c5a71d1f82001bdaaa6d",  # "Флюоресцентная булка R2-D3"
            "61c0c5a71d1f82001bdaaa6c"]  # "Краторная булка N-200i"
    
    SAUCES = ["61c0c5a71d1f82001bdaaa72",  # "Соус Spicy-X"
              "61c0c5a71d1f82001bdaaa73",  # "Соус фирменный Space Sauce"
              "61c0c5a71d1f82001bdaaa74",  # "Соус традиционный галактический"
              "61c0c5a71d1f82001bdaaa75"]  # "Соус с шипами Антарианского плоскоходца"
    
    FILLINGS = ["61c0c5a71d1f82001bdaaa6f",  # "Мясо бессмертных моллюсков Protostomia"
                "61c0c5a71d1f82001bdaaa70",  # "Говяжий метеорит (отбивная)"
                "61c0c5a71d1f82001bdaaa71",  # "Биокотлета из марсианской Магнолии"
                "61c0c5a71d1f82001bdaaa6e",  # "Филе Люминесцентного тетраодонтимформа"
                "61c0c5a71d1f82001bdaaa76",  # ""Хрустящие минеральные кольца"
                "61c0c5a71d1f82001bdaaa78",  # "Кристаллы марсианских альфа-сахаридов"
                "61c0c5a71d1f82001bdaaa77",  # "Плоды Фалленианского дерева"
                "61c0c5a71d1f82001bdaaa79",  # "Мини-салат Экзо-Плантаго"
                "61c0c5a71d1f82001bdaaa7a"]  # "Сыр с астероидной плесенью"

    WRONG_INGREDIENT_HASHES = ["",                              # Пустая строка
                               "d",                             # 1 символ                              
                               "61c0c5a71d1f82001bdaaa6",       # 23 символа
                               "99d999net999999799959989",      # Несуществующий хеш
                               "61c0c5a71d1f82001bdaaa6da",     # 25 символов         
                               "61c0c5a71d1f82001bdaaa6d" * 5,  # Длинный хэш 
                               "61с0с5а71d1f82001bdааа6d"]      # Верный хеш, но с русскими буквами

class ExpectedErrors:
        
    CREATE_USER_EXISTS_ERROR = "User already exists"  # Ошибка при создании пользователя с уже существующим логином
    CREATE_USER_REQUIRED_FIELDS_ERROR = "Email, password and name are required fields"  # Ошибка при создании пользователя без обязательных полей
    LOGIN_USER_INVALID_CREDENTIALS_ERROR = 'email or password are incorrect'  # Ошибка при авторизации пользователя с неверным логином и/или паролем
    CREATE_ORDER_WITHOUT_AUTH_ERROR = "Unauthorized"  # Ошибка при попытке создания заказа без авторизации
    CREATE_ORDER_WITHOUT_INGREDIENTS_ERROR = "Ingredient ids must be provided"  # Ошибка при попытке создания заказа без ингредиентов
