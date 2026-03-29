from collections import Counter

def popular_words(q, text_all_in_one):

    words = text_all_in_one.lower().replace(".", " ").split()
    counter = Counter(words)

    return counter.most_common(q)


text1 = "This is a sample text with some repeated words."
text2 = "Another sample text with different words."
text3 = "Text processing is fun when words repeat."

text_all_in_one = text1 + text2 + text3
result = popular_words(5, text_all_in_one)

print("5 самых популярных слов:")

for word, count in result:
    print(f"{word}: {count}")
#------------------------------------------------------------------------
from collections import defaultdict

def group_tasks(tasks):

    categories = defaultdict(list)

    for task, category in tasks.items():
        categories[category].append(task)
    return dict(categories)


tasks = {
    "task1": "работа",
    "task2": "учёба",
    "task3": "развлечения",
    "task4": "работа",
    "task5": "учёба"
}

result = group_tasks(tasks)

print("Группировка по категориям:", "\n", result)
print("{")
for category, tasks in result.items():
    print(f"'{category}': {tasks},")
print("}")
#------------------------------------------------------------------------
def find_tasks(tasks, category):

    result = []

    for task, cat in tasks.items():
        if cat == category:
            result.append(task)

    return result


tasks = {
    "task1": "работа",
    "task2": "учёба",
    "task3": "развлечения",
    "task4": "работа",
    "task5": "учёба"
}

category = "учёба"

result = find_tasks(tasks, category)

print(f"Задачи для категории '{category}': \n {result}")
#------------------------------------------------------------------------
from collections import defaultdict

def count_pages(pages):

    visits = defaultdict(int)

    for page in pages:
        visits[page] += 1

    return dict(visits)


pages = ["home", "about", "home", "products", "home", "contact", "products"]
result = count_pages(pages)
print("Посещения страниц:", result)
#------------------------------------------------------------------------
from collections import defaultdict

def group_words(words):

    groups = defaultdict(list)

    for word in words:
        length = len(word)
        groups[length].append(word)

    return groups


words = ["apple", "banana", "kiwi", "grape", "orange", "peach"]
result = group_words(words)

print("Слова по длине:")
for length, words in result.items():
    print(f"{length}: {words}")
#------------------------------------------------------------------------

counter = 0

def increment_counter():
    global counter
    counter += 1


increment_counter()
increment_counter()

print("Вызовов функции:", counter)

#------------------------------------------------------------------------

from collections import OrderedDict

def sort_tasks(tasks):

    # сначала собираем ключи по приоритету
    high = [k for k, v in tasks.items() if v == "высокий"]
    medium = [k for k, v in tasks.items() if v == "средний"]
    low = [k for k, v in tasks.items() if v == "низкий"]

    # перемещаем высокий приоритет в начало
    for key in high:
        tasks.move_to_end(key, last=False)

    # затем средний (но после высокого)
    for key in medium:
        tasks.move_to_end(key)

    return tasks


tasks = OrderedDict({
    "task1": "низкий",
    "task2": "средний",
    "task3": "высокий",
    "task4": "низкий",
    "task5": "высокий"
})

sort_tasks(tasks)

print("Очередь задач:")
for task, priority in tasks.items():
    print(f"{task}: {priority}")
#------------------------------------------------------------------------
def ordered_tasks(tasks):
    keys_to_end = [key for key, value in tasks.items() if "низкий" in value]
    keys_to_start = [key for key, value in tasks.items() if "высокий" in value]
    for key in keys_to_end:
        tasks.move_to_end(key)
    for key in keys_to_start:
        tasks.move_to_end(key, last=False)
    return tasks
print(f"Очередь задач: {ordered_tasks(tasks)}")
#------------------------------------------------------------------------

from collections import defaultdict

def group_students_by_faculty(students):
    faculty_dict = defaultdict(list)
    for name, faculty in students:
        faculty_dict[faculty].append(name)
    return dict(faculty_dict)

students = [
("Иван", "Физика"),
("Мария", "Математика"),
("Пётр", "Физика"),
("Анна", "Математика"),
("Олег", "Информатика"),
("Наталья", "Физика"),
]
result = group_students_by_faculty(students)
print("Факультеты и студенты:")
for faculty, names in result.items():
    print(f"{faculty}: {names}")