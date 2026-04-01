product = {
    "id": "UT-00001",
    "name": "Чайник Bosch",
    "price": 4500.00,
    "stock": 12,
    "is_active": True
}
# 1. Чтение значения по ключу
#print(f"Товар: {product['name']}, Цена: {product['price']}")

# 1. Создаем словарь
partner = {
    "name": "Партнер ABC",
    "inn": "7701010101", # ИНН обычно строка с цифрами
    "balance": 499
}

# 2. Увеличиваем баланс (аналог: Структура.Баланс = Структура.Баланс + 500)
partner["balance"] += 500

# 3. Добавляем список тегов
partner["tags"] = ["VIP", "Надежный"]

# 4. Удаляем ИНН (используем del или pop)
# del partner["inn"] — просто удаление
partner.pop("inn", None) # Безопасное удаление: если ключа нет, ошибки не будет

# 5. Вывод
tags_str = ", ".join(partner['tags'])
print(f"Контрагент: {partner['name']}, Баланс: {partner['balance']}, {tags_str}")

city = partner.get("city", "Краснодар")
print(f"Местонахождение клиента: {city}")

# 2. Ищем скидку (если её нет в словаре, ставим 0)
discount = partner.get("discount", 0)
print(f"Персональная скидка: {discount}%")


# Продолжение задачи 4 

document = {
    "number": "РН-001",
    "date": "2023-10-25",
    "customer": "ООО Вектор", 
    "items": [] # Добавили пустой список заранее
}
document["items"].append({"name": "Монитор", "price": 15000, "qty": 2})
document["items"].append({"name": "Мышь", "price": 1200, "qty": 5})

СуммаПервойСтроки = document['items'][0]['price'] * document['items'][0]['qty']
#СуммаВторойСтроки = document['items'][1]['price'] * document['items'][1]['qty']
ВтораяСтрока = document['items'][1]
СуммаВторойСтроки = ВтораяСтрока.get('price', 0) * ВтораяСтрока.get('qty', 0)


print(f"Сумма двух строк = {СуммаПервойСтроки + СуммаВторойСтроки} от {document['date']}")
