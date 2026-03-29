# products = ["Молоко", "Хлеб", "Сахар-песок", "Подсолнечное масло", "Шоколадный батончик","Мороженое"]
# print(*products, sep="\n")

# data = [("апельсин", 5), ("вишня", 12), ("киви", 18), ("ананас", 7), ("яблоко", 20)]
# for item in data:
#     product, quantity = item
#     if quantity > 10:
#         print(f"Товар : {product:10} | цена : {quantity}")

# products = [
#  ("Кофе", 127.99),
#  ("Чай", 52.49),
#  ("Шоколад", 81.99)
# ]
#
# discount = 17
# print(f"{'Title':10} | {'Price':^10} | {'Discount':^11} | {'Total price':^10}")
# print("-"*50)
# for item in products:
#     product, price = item
#     total_price = price-discount*price/100
#     print(f"{product:10} | {price:>10} | {discount:>10}% | {total_price:>10.2f}")

products = [
("Молоко", 3, 10),
("Хлеб", 1, 5),
("Сахар-песок", 2, 15),
("Подсолнечное масло", 5, 3),
("Шоколадный батончик", 4, 20),
("Мороженое", 3, 20)
]

lenth_1 = 0
lenth_2 = 0
lenth_3 = 0

for product, price, q_ty in products:
    lenth_1 = max(lenth_1, len(product))
    lenth_2 = max(lenth_2, len(str(price)))
    lenth_3 = max(lenth_3, len(str(q_ty)))
    # if len(product) > lenth_1:
    #     lenth_1 = len(product)
    # if len(str(price)) > lenth_2:
    #     lenth_2 = len(str(price))
    #     print(lenth_2)
    # if len(str(q_ty)) > lenth_3:
    #     lenth_3 = len(str(q_ty))
title = f"| Название {(lenth_1 - 4) * ' '}|{(lenth_2+2) * ' '}Цена |{(lenth_3) * ' '}Количество |"
print(title)
print(len(title) * '-')
for item in products:
    print(f'| {item[0]:{(lenth_1 + 4)}} | {item[1]:>{(lenth_2 + 5)}.2f} | {item[2]:{(lenth_3 + 9)}} |')

# clients = [
#  ("Иван", "Иванов", 10, [("Кофе", 100.00), ("Чай", 200.00)]),
#  ("Анна", "Смирнова", 15, [("Шоколад", 150.00), ("Печенье", 50.00)]),
#  ("Петр", "Сидоров", 20, [("Чайник", 1000.00), ("Кружка", 300.00)])
# ]
# total = 0
# for client in clients:
#     name, surname, discount, items = client
#     data = []
#     total = 0
#     for item in items:
#         product, price = item
#         data.append(f'\t- {product}: {price:.2f}')
#         total += price
#     data = '\n'.join(data)
#     total_price = total * (1-discount/100)
#     #break
#     print(f"""Уважаемый {name} {surname},
# Спасибо за покупку в нашем магазине!
# Вы купили следующие товары:\n{data}
# Общая сумма покупок: {total:.2f}
# Ваша скидка: {discount}%
# Сумма с учётом скидки: {total_price:.2f}
# Благодарим за покупку!\n""")

# Примеры с конспекта
# numbers = [10, 20, 15, 30, 25, 35]
# for index, value in enumerate(numbers[:-1]): # Проходим по списку, кроме последнего элемента
#     if value > numbers[index + 1]:
#         print(f"{value} больше, чем {numbers[index + 1]}")
#
#
# my_tuple = (1, 2, 3, 2, 4, 2)
# count_of_twos = my_tuple.count(2)
# print(count_of_twos)
#
# my_tuple = (10, 20, 30, 20, 40)
# index_of_twenty_in_range = my_tuple.index(20, 2) # Начинаем поиск с индекса 2
# print(index_of_twenty_in_range)
#
# numbers = (10, 15, 20, 25, 30)
# average = sum(numbers) / len(numbers)
# greater_than_avg = tuple()
# for num in numbers:
#     if num > average:
#         greater_than_avg += (num,)
# print("Элементы больше среднего:", greater_than_avg)

#---------------------------------------------------------------------------
#Summary 20.02                                                             |
#---------------------------------------------------------------------------
# Дан список точек. Каждая точка — это либо кортеж `(x, y)`, либо кортеж `(x, y, z)`.
# Напишите обработчик, который:
#
# 1. `(0, 0)` или `(0, 0, 0)` — пишет "Точка в начале координат".
# 2. `(x, 0)` — пишет "Точка на оси X в позиции {x}".
# 3. `(x, y)` — пишет "Точка на плоскости".
# 4. `(x, y, z)` — пишет "Точка в 3D пространстве".

# points = [
#     (0, 0),             # Начало координат (2D)
#     (0, 0, 0),          # Начало координат (3D)
#     (10, 0),            # Точка на оси X
#     (5, 5),             # Обычная точка 2D
#     (1, 2, 3),          # Обычная точка 3D
#     (0, 5, 0),          # Точка в 3D, не попадет в специфические правила (кроме общего 3D)
#     (42,),              # Ошибка: всего одна координата
#     "центр"             # Ошибка: не кортеж
# ]
# for point in points:
#     if isinstance(point, str):
#         print("Ошибка: не кортеж")
#     elif isinstance(point, tuple):
#         if len(point) == 1:
#             print("Ошибка: всего одна координата")
#         elif len(point) > 3:
#             print("Ошибка")
#         elif len(point) == 2:
#             x, y = point
#             if x == 0:
#                 print("Точка на оси Y")
#             elif y == 0:
#                 print("Точка на оси Y")
#             else:
#                 print(x, y)
#         else:
#             x, y, z = point
#             if (x, y, z) == (0, 0, 0):
#                 print("# Начало координат (3D)")
#             elif x and y and z:
#                 print("Обычная точка 3D")
#             else:
#                 print("Точка в 3D, не попадет в специфические правила (кроме общего 3D)")

#-------------------------------------------------------------------------------------------------------
# Напишите программу, которая принимает список (команду) и обрабатывает её.
#
# * `["quit"]` — вывести "Система завершена".
# * `["load", filename]` — вывести "Загрузка файла: {filename}".
# * `["move", x, y]` — вывести "Переход в координаты {x}, {y}".
# * Любая другая структура — "Ошибка: неизвестная команда".

# commands = [
#     ["quit"],                  # Идеальное совпадение
#     ["load", "database.db"],   # Совпадение с переменной
#     ["move", 10, 50],          # Совпадение с двумя переменными
#     ["move", 0],               # Ошибка: не хватает координаты (y)
#     ["restore", "backup.zip"], # Ошибка: неизвестное слово
#     "просто строка",           # Ошибка: не список
#     []                         # Ошибка: пустой список
# ]
#
# for command in commands:
#     print(command, end=" ")
#
#     match command:
#         case ["quit"]:
#             print("Система завершена")
#         case ["load", file_name]:
#             print(f'Загрузка файла: {file_name}')
#         case ["move", x, y]:
#             print(f'Переход в координаты {x}, {y}')
#         case _:
#             print('Error')
#---------------------------------------------------------------------------------
# Дан список событий, где каждое событие — это кортеж. Нужно классифицировать их:
#
# 1. `("ERROR", code, message)` — где `code` это число. Вывести: "Критическая ошибка {code}: {message}".
# 2. `("ERROR", message)` — если кода нет (сообщение — строка). Вывести: "Общая ошибка: {message}".
# 3. `("INFO", *data)` — если это инфо-сообщение с любым количеством дополнительных данных. Вывести: "Инфо: {data}".

# logs = [
#     ("ERROR", 404, "Not Found"),       # Критическая ошибка (есть код)
#     ("ERROR", "Access Denied"),        # Общая ошибка (только текст)
#     ("INFO", "System started"),        # Инфо с одним параметром
#     ("INFO", "User login", "admin", "192.168.1.1"), # Инфо с группой параметров
#     ("ERROR", "500", "Server Error"),  # Ошибка: 500 здесь строка, а не число!
#     ("DEBUG", "Tracing..."),           # Неизвестный тип
#     "Corrupted data"                   # Вообще не кортеж
# ]
#
# for log in logs:
#     print(log, end=" ")
#     match log:
#         case ("ERROR", int(code), message):
#             print(f"Критическая ошибка {code}: {message}")
#         case ("ERROR", message):
#             print(f'Общая ошибка: {message}')
#         case ("INFO", *message):
#             print(f'Инфо: {message}')
#         case _:
#             print("Error")
#---------------------------------------------------------------------------------------
# Представьте, что вы обрабатываете данные о пользователях. Входные данные — список: `[имя, [роль, уровень_доступа]]`.
# Напишите `match`, который:
#
# * Если роль "admin" и уровень выше 10 — пишет "Доступ разрешен: {имя}".
# * Если роль "guest" (уровень не важен) — пишет "Ограниченный доступ".
# * Во всех остальных случаях — "Доступ запрещен".

# users = [
#     ["Alice", ["admin", 15]],    # Пройдет: админ, уровень > 10
#     ["Bob", ["admin", 5]],      # Не пройдет: админ, но уровень низкий
#     ["Charlie", ["guest", 1]],   # Пройдет: гость
#     ["Dave", ["editor", 20]],    # Не пройдет: роль не подходит
#     ["Eve", "invalid_data"],     # Не пройдет: структура вложенности нарушена
#     ["Frank", ["guest", 100]]    # Пройдет: гость (уровень не важен)
# ]

# for user in users:
#     print(user)
#     match user:
#         case [name, ['admin', int(level)]] if level > 10:
#             print(f'Доступ разрешен: {name}')
#         case [_, ['guest', _]]:
#             print('Ограниченный доступ')
#         case _:
#             print('Доступ запрещен')
#---Serega style ----------------------------------------------
# for u, *s in users:
#     print("Доступ разрешен" if s[0][0] == "admin" and len(s[0]) == 2 and s[0][1] > 10 else "Ограниченный доступ" if s[0][0] == "guest" else "Доступ запрещен")
#--------------------------------------------------------------
participants = [
 ("Иван", "Иванов", "Бег на 100м", 1, (0, 9.58)),
 ("Мария", "Петрова", "Плавание", 2, (1, 2.34)),
 ("Сергей", "Сидоров", "Велогонка", 3, (25, 15.10)),
 ("Анна", "Смирнова", "Марафон", 1, (120, 34.56)),
 ("Дмитрий", "Ковалёв", "Прыжки в длину", 1, (0, 8.25))]
spisok = ['Поздравляем с победой!', 'Отличный результат!', 'Вы заняли призовое место!', 'Удачи в следующий раз!']
for first_name, last_name, sport_type, place, end_time in participants:
    print(f'{first_name} {last_name}, спасибо за участие в {sport_type}! {spisok[place - 1]}')
print('\nОТЧЁТ ПО МЕРОПРИЯТИЮ:')
head = f'{'Имя':7} {'Фамилия':10} {'Вид спорта':15} {'Место':5} {'Время завершения'}'
print(head)
print('-' * len(head))
total_time = 0
for first_name, last_name, sport_type, place, end_time in participants:
    print(f'{first_name:7} {last_name:10} {sport_type:15} {place:5} {end_time[0]:>10}:{end_time[1]:>05.2f}')
    total_time += end_time[0] * 60 + end_time[1]
total_time = total_time / len(participants)
total_min = total_time // 60
total_sec = total_time % 60
print('-' * len(head))
print(f'Общее количество участников: {len(participants)}')
print(f'Среднее время завершения: {int(total_min)} мин {total_sec:.2f} сек')