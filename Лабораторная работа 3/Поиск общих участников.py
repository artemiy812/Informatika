def find_common_participants(group1, group2, separator=','): # Функция для определения общих участников
    list1 = group1.split(separator)   # Разделяем строки
    list2 = group2.split(separator)

    list = [] # Создаем пустой список для общих участников

    for participant in list1: # Перебираем всех участников из 1 группы
        if participant in list2 and participant not in list:  # Если участник есть во 2 группе и его нет в списке общих участников
            list.append(participant)

    list.sort() # Сортируем список

    return list


participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

result = find_common_participants(participants_first_group, participants_second_group, '|') # Проверяем работу функции с разделителем отличным от запятой
print(f"Общие участники: {result}")