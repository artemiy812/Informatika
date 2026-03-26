def find_index_item(items_list, need_item): # функция для поиска индекса товара
    for i in range(len(items_list)): # перебираем все элементы списка с их индексами
        if items_list[i] == need_item: # если нашли нужный товар
            return i  # возвращаем индекс
    return None # если не нашли

items_list = ['яблоко', 'банан', 'апельсин', 'груша', 'киви', 'банан']

for find_item in ['банан', 'груша', 'персик']:
    index_item = find_index_item(items_list, find_item)
    if index_item is not None:
        print(f"Первое вхождение товара '{find_item}' имеет индекс {index_item}.")
    else:
        print(f"Товар '{find_item}' не найден в списке.")
