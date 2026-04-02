import json # Импортируем библиотеку для работы с JSON

def task() -> float: # Открываем файл 'data.json' для чтения ('r')
    with open('input.json', 'r') as file: # Используем относительный путь
        data = json.load(file) # Превращаем в список Python

    total_sum = 0.0  # Переменная, где будет копиться итоговая сумма

    for item in data: # С помощью цикла проходим по каждому словарю в списке
        product = item["score"] * item["weight"] # Умножаем значение по ключу "score" на значение по ключу "weight"
        total_sum += product # Добавляем к общей сумме

    return round(total_sum, 3) # Возвращаем результат, округленный до 3 знаков после запятой

print(task())