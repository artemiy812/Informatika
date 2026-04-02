import csv # Импортируем библиотеку для работы с CSV
import json # Импортируем библиотеку для работы с JSON

INPUT_FILENAME = "input.csv"
OUTPUT_FILENAME = "output.json"


def task() -> None:
    data = []  # создаем пустой список для будущих данных

    with open(INPUT_FILENAME, mode="r", encoding="utf-8") as csv_f:  # Открываем файл для чтения
        reader = csv.DictReader(csv_f)  # Читаем файл в виде словарей (ключ-значение)

        for row in reader:
            data.append(row)  # кладем каждую готовую строку в наш список

    with open(OUTPUT_FILENAME, mode="w", encoding="utf-8") as json_f: # Открываем файл, чтобы записать результат
        json.dump(data, json_f, indent=4, ensure_ascii=False) # Превращаем список в JSON-текст с отступом 4 пробела


if __name__ == '__main__':
    task()  # запускаем нашу функцию

    with open(OUTPUT_FILENAME) as output_f: # Печатаем содержимое итогового файла для проверки
        for line in output_f:
            print(line, end="")
