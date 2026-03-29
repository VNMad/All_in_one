products = ["Bread", "Butter", "Cheese", "Milk", "Eggs"]
if "Milk" in products:
    position = products.index("Milk") + 1
    print('Товар "Milk" в списке покупок:', position)
else:
    print('Товар "Milk" отсутствует в списке покупок')
#-----------------------------------------------------------------------------
text = "Python is a great programming language. Python is popular and powerful."
text_new = text.lower().replace(".", "").split()
words = []
for word in text_new:
    if word not in words:
        words.append(word)
words.sort()
print("Количество уникальных слов:", len(words))
print("Уникальные слова:", words)
#-------------------------------------------------------------------
sentence = "Programming in Python is both fun and educational"
words = sentence.split()
longest_word = words[0]
for word in words:
    if len(word) > len(longest_word):
        longest_word = word
print("Самое длинное слово:", longest_word)
print("Длина слова:", len(longest_word))
#------------------------------------------------------------------
numbers = [4, 7, 1, 6, 3, 8, 2]
res = []
for item in numbers:
    if item < 5:
        numbers.remove(item)
        res.append(item)
numbers.sort()
print(f"Перемещённые элементы: {numbers + res}")
#-----------------------------------------------------------------
import copy

weights = [3, 4, 9, 8, 2, 5, 3, 6, 1, 7, 1, 1, 2, 4]
max_weight = 10
weights.sort(reverse=True)
boxes = []
while weights:
    current_box = []
    current_sum = 0
    for weight in copy.copy(weights):
        if current_sum + weight <= max_weight:
            current_box.append(weight)
            current_sum += weight
            weights.remove(weight)
    boxes.append(current_box)
for i, box in enumerate(boxes, 1):
    print(f"Ящик {i}: {box}")











