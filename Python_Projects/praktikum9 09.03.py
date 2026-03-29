numbers = [16, 18, 1, 6, 3, 2, 6, 2, 14, 3, 20, 15, 19, 4, 18, 15, 15, 4, 20, 18]
result = set()
for num in numbers:
    if num % 3 == 0 or num % 5 == 0:
        result.add(num)
print(result)

dict1 = {"a": 1, "b": 2, "c": 3}
dict2 = {"b": 5, "d": 7, "a": 8}
print("Общие ключи:", dict1.keys() & dict2.keys())

words = ["apple", "banana", "cherry", "date"]
result = {}
for word in words:
    result[word] = len(word)
print(result)

dict1 = {"a": 1, "b": 2}
dict2 = {"a": 1, "b": 2, "c": 3}
#if set(dict1.items()) <= set(dict2.items()):
if set(dict1.items()).issubset(set(dict2.items())):
    print("Первый словарь является подмножеством второго.")

data = {"a": None, "b": 2, "c": "", "d": [], "e": [1, 2]}
for key in list(data.keys()):
    if not data[key]:
        del data[key]
print(data)

book = {1: "Начало истории", 2: None, 3: "Глава 1", 4: None, 5: "Глава 2"}
for page in book:
    if book[page] is None:
        book[page] = "Страница потеряна"
print(book)

grades = {"anna": [5, 4, 3, 5], "bennet": [3, 2, 4], "john": [5, 5, 5]}
result = {}
for student in grades:
    scores = grades[student]
    avg(scores)    #avg = sum(scores) / len(scores)
    result[student] = {"оценки": scores, "средний балл": avg}
print(result)
#-------------------------------------------------------------------
recipes = {
    ("flour", "egg", "milk"): "Pancakes",
    ("egg", "milk", "butter"): "Omelette",
    ("flour", "sugar", "butter"): "Cookies",
    ("flour", "egg", "butter", "sugar"): "Cake",
    ("milk", "flour", "egg"): "Waffles",
    ("butter", "milk", "egg"): "Scrambled Eggs",
    ("flour", "milk", "sugar", "butter"): "Sweet Bread"
}
recipe_dict = {}
# группируем рецепты по ингредиентам
for ingredients, name in recipes.items():
    key = frozenset(ingredients)
    if key not in recipe_dict:
        recipe_dict[key] = []
    recipe_dict[key].append(name)
# вывод всех рецептов
for ingredients, names in recipe_dict.items():
    print(set(ingredients), "->", names)
# ввод пользователя
user_input = input("Введите ингредиенты через пробел: ").split()
user_set = set(user_input)
found = []
for ingredients, names in recipe_dict.items():
    if ingredients.issubset(user_set):
        found.extend(names)
if found:
    print("Доступные рецепты:", ", ".join(found))
else:
    print("Нет рецептов")
#----------------------------------------------------------------
recipes = {
    ("flour", "egg", "milk"): "Pancakes",
    ("egg", "milk", "butter"): "Omelette",
    ("flour", "sugar", "butter"): "Cookies",
    ("flour", "egg", "butter", "sugar"): "Cake",
    ("milk", "flour", "egg"): "Waffles",
    ("butter", "milk", "egg"): "Scrambled Eggs",
    ("flour", "milk", "sugar", "butter"): "Sweet Bread"
}
_ingredients = "milk egg butter flour"   # input("Введите ингредиенты: ")
_ingredients = set(_ingredients.split())

new_recipes = []

for ingredients, name in recipes.items():
    if set(ingredients) <= _ingredients:
        new_recipes.append(name)

res = ', '.join(new_recipes) if new_recipes else 'No receipts'
print(res)
#---------------------------------------------------------------------
students = {
    "Alice": ["Math", "Physics"],
    "Bob": ["Math", "Physics"],
    "Charlie": ["Chemistry", "Biology"],
    "David": ["Math", "Physics"],
    "Eve": ["Chemistry", "Biology"]
}

# Словарь для группировки
groups = {}

for student, subjects in students.items():
    key = frozenset(subjects)  # Используем frozenset как ключ
    if key not in groups:
        groups[key] = []
    groups[key].append(student)

# Вывод результата
for subjects_set, student_list in groups.items():
    subjects_sorted = sorted(subjects_set)
    print(f"Группа с предметами: {', '.join(subjects_sorted)}: {student_list}")
#------------------------------------------------------------------------------
english_words = {
    "Butterfly": "Бабочка",
    "Training": "Обучение",
    "Restaurant": "Ресторан",
    "Programming": "Программирование",
}

while True:
    word = input("Введите слово на английском (или 'exit' для выхода): ").strip()
    if word.lower() == 'exit':
        print("Программа завершена.")
        break

    # Проверяем, есть ли слово в словаре
    if word in english_words:
        print(f"Перевод: {english_words[word]}")
    else:
        print("Перевод отсутствует.")
        add = input("Хотите добавить перевод? (да/нет): ").strip().lower()
        if add == 'да':
            new_translation = input(f'Введите перевод для слова "{word}": ').strip()
            english_words[word] = new_translation
            print(f'Слово "{word}" добавлено в словарь.')
