# user_string = "1 2 3 4 5"
# sum_nums = 0
#
# print(user_string.split())
# for elem in user_string.split():
#     sum_nums += int(elem)

# print(sum_nums)

"""Обратный список
Задача: Напишите программу, которая принимает строку с числами через пробел и
выводит его в обратном порядке. Обратите внимание, что в списке должны быть
именно числа, а не строки.
Пример вывода: Введите список чисел через пробел: 1 2 3 4 5
Обратный список: [5, 4, 3, 2, 1]"""

# user_string = "1 2 3 4 5"
# new_list = []
#
# for elem in user_string.split()[::-1]:
#     new_list.append(int(elem))
#
# print(new_list)

# user_string = "1 2 3 4 5".split()[::-1]
# new_list = [0] * len(user_string)
#
# for i in range(len(new_list)):
#     new_list[i] = int(user_string[i])
#
# print(new_list)
#
# user_string = "1 2 3 4 5"
#
# new_list = list(map(int, reversed(user_string.split())))
# print(new_list)


"""Сумма чётных и нечётных чисел
Задача: Напишите программу, которая подсчитывает сумму чётных и нечётных
чисел в списке по отдельности.
Данные: numbers = [-1, 8, 2, 0, -3, -9, -1, 10, 7, -4]
Пример вывода: Изначальный список: [-1, 8, 2, 0, -3, -9, -1, 10, 7, -4] Сумма чётных: 16
Сумма нечётных: -7"""


# numbers = [-1, 8, 2, 0, -3, -9, -1, 10, 7, -4]
#
# odd = 0
# even = 0
#
# for elem in numbers:
#     if elem % 2:
#         odd += elem
#     else:
#         even += elem
#
# print(f"Сумма четных: {even}")
# print(f"Сумма нечётных: {odd}")



"""Максимальное число
Задача: Напишите программу, которая выводит наибольшее число в списке, не
используя встроенную функцию max(), а также его индекс в списке.
Данные: numbers = [3, 12, 8, 22, 9, 25, 6, 23, 8, 7]
Пример вывода: Список чисел: [3, 12, 8, 22, 9, 25, 6, 23, 8, 7] Наибольшее число: 25
Индекс числа: 5"""

# numbers = [3, 12, 8, 22, 9, 25, 6, 23, 8, 7]
#
# max_num = numbers[0]
# num_idx = 0
# for i in range(len(numbers)):
#     if numbers[i] > max_num:
#         max_num = numbers[i]
#         num_idx = i
#
# print(max_num)
# print(num_idx)


"""Перестановка соседних элементов
Задача: Напишите программу, которая меняет местами соседние элементы списка.
Данные: numbers = [1, 2, 3, 4, 5]
Пример вывода: Изначальный список: [1, 2, 3, 4, 5] Список после перестановки: [2, 1,
4, 3, 5]"""

# numbers = [1, 2, 3, 4, 5]
#
# for i in range(0, len(numbers) -1,2):
#     numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]
#     print(numbers)


"""Числа и слова
Задача: Напишите программу, которая обрабатывает строку, содержащую слова и
целые числа, разделённые пробелами. Программа должна преобразовать строку в
список, где числа преобразуются в тип int, а остальные элементы остаются
строками и начинаются с заглавной буквы.
Данные: text = "apple 42 banana 3 100 orange"
Пример вывода: Изначальная строка: apple 42 banana 3 100 orange Результат:
['Apple', 42, 'Banana', 3, 100, 'Orange']"""

# text = "apple 42 banana 3 100 orange"
# res_list = []
# print(text.split())
# for elem in text.split():
#     if elem.isalpha():
#         res_list.append(elem.title())
#     elif elem.isdigit():
#         res_list.append(int(elem))
# print(res_list)

"""Кодирование строки 
Задача: Напишите программу, которая принимает строку и кодирует её с помощью следующего правила: 
каждая последовательность одинаковых символов заменяется на символ и количество его повторений. 
Например, строка aaaabbc превращается в a4b2c1. 
Пример вывода: Введите строку: aaaabbc Закодированная строка: a4b2c1"""

# text = "aaaabbc"
# result = ""
# prev = text[0]
# counter = 0
#
# for char in text:
#     if char == prev:
#         counter += 1
#     else:
#         result += prev + str(counter)
#         prev = char
#         counter = 1
#
# result += prev + str(counter)
# print("Закодированная строка:", result)

# text = "aaaabbc"
#
# result = []
# prev = text[0]
# count = 0
#
# for char in text[0:]:
#     if char == prev:
#         count += 1
#     else:
#         result.append(prev)
#         result.append(str(count))
#         prev = char
#         count = 1
#
# # последняя группа
# result.append(prev)
# result.append(str(count))
#
# print("Закодированная строка:", ''.join(result))

'''Проверка формата email Задача: Напишите программу, которая проверяет, начинается ли строка с буквы, 
содержит ли в себе символ @, и заканчивается ли на .com или .de. 
Пример вывода: Введите email: user@example.com Корректный формат? True'''

# email = "0v_nmad@mail.de"
# # is_valid = (
# #     email[0].isalpha() and
# #     "@" in email and
# #     (email.endswith(".com") or email.endswith(".de"))
# # )
# # print("Корректный формат?", is_valid)
#
# first_char = email[0]
# if (('a' <= first_char <= 'z' or 'A' <= first_char <= 'Z' or '0' <= first_char <= '9') and ('@' in email)
#         and (email[-4:] == ".com" or email[-3:] == ".de")):
#     print("Корректный формат?", True)
# else:
#     print("Корректный формат?", False)

'''Звёздочки вместо чисел Задача: Напишите программу, которая заменяет все цифры в строке на звёздочки *. 
Пример вывода: Введите строку: My number is 123-456-789 Результат: My number is --*** '''
# text = "123-456-789"
# result = ""
# for char in text:
#     if '0' <= char <= '9':
#         result += '*'
#     else:
#         result += char
# print("Результат:", result)

'''Развернуть слова
Задача: Напишите программу, которая разворачивает каждое слово в строке, сохраняя их порядок. 
Пример вывода: Введите строку: Python is fun Результат: nohtyP si nuf'''

text = "Python is fun"

# words = text.split()
# result = []
# for word in words:
#     result.append(word[::-1])
# print("Результат:", " ".join(result))

# result = ""
# word = ""
#
# for char in text + " ":
#     if char != " ":
#         word = char + word
#     else:
#         result += word + " "
#         word = ""
#
# print("Результат:", result.strip())

''' Количество символов Задача: Напишите программу, которая подсчитывает количество букв, цифр и пробелов 
в строке. Также выведите количество остальных символов. 
Пример вывода: Введите строку: Python 3.12 is awesome! Буквы: 15 Цифры: 3 Пробелы: 3 Остальные символы: 2'''

# text = "Python 3.12 is awesome!"
#
# letters = 0
# digits = 0
# spaces = 0
# others = 0
#
# for char in text:
#     if ('a' <= char <= 'z') or ('A' <= char <= 'Z'):
#         letters += 1
#     elif '0' <= char <= '9':
#         digits += 1
#     elif char == ' ':
#         spaces += 1
#     else:
#         others += 1
#
# print("Буквы:", letters)
# print("Цифры:", digits)
# print("Пробелы:", spaces)
# print("Остальные символы:", others)

'''По одному пробелу Задача: Напишите программу, которая удаляет в строке лишние пробелы, оставляя только 
по одному пробелу между словами. Данные: text = " Hello, World! How are you? " 
Пример вывода: Строка: ' Hello, World! How are you? ' Результат: 'Hello, World! How are you?'''
# text = "  Hello,    World!    How    are    you   ? "
#
# result = ""
# prev_space = 0
#
# for char in text:
#     if char == ' ':
#         if prev_space:
#             result += char
#         prev_space = 0
#     else:
#         result += char
#         prev_space = 1
#
# # убираем пробелы в начале и в конце
# if result[0] == ' ':
#     result = result[1:]
#
# if result[-1] == ' ':
#     result = result[:-1]
#
# print("Строка:", text)
# print("Результат:", result)

'''Все позиции подстроки Задача: Напишите программу, которая ищет подстроку в строке и выводит все индексы 
начала вхождения подстроки. Пример вывода: Строка: Banana bAnana baNAna 
Подстрока: ban Позиция: 0 Позиция: 7 Позиция: 14 '''
# text = "Banana bAnana baNAna"
# sub = "ban"
#
# text_lower = text.lower()
# sub_lower = sub.lower()
#
# sub_len = len(sub_lower)
#
# for i in range(len(text_lower) - sub_len + 1):
#     if text_lower[i:i + sub_len] == sub_lower:
#         print("Позиция:", i)


# x = "Hello world!"
# print("  \t \n ".isspace())
# print("true" if x.endswith("world!") else "Net")
# print("½".isnumeric())
# print("645786".isascii())
# '''проверяет, все ли символы в строке являются печатаемыми, например без символа перевода строки'''
# print("Hello\tWorld".isprintable())
#
# for hour in range(24):
#     for minute in range(60):
#         if minute < 10:
#             print("Время (часов:минут): ", hour, ':0', minute, sep='')
#         else:
#             print("Время (часов:минут): ", hour, ':', minute, sep='')

# text = "I have 5 apples and 10 oranges, price is 0.5 each. Card number is ....3672."
#
# #words = text.split()
#
# for word in text:
#      if text.isdigit():
#         new_number = str(int(word) * 10)
#         text = text.replace(word, new_number)
#
# print(text)

# pi = 3.14159
# text = "The value of pi is approximately %.2f." % pi
# print(text)

