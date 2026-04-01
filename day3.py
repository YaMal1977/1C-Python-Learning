warehouses = ["Основной склад", "Склад готовой продукции", "Торговый зал"]
warehouses.append("удаленный склад")
print(f"Всего складов в списке: {len(warehouses)}")
print(f"Самый важный склад: {warehouses[0]}")
if "Торговый зал" in warehouses:
    print("Торговый зал доступен для отгрузки")

# 2. Списки
orders = ["ЗА-001", "ЗА-002", "ЗА-003", "ЗА-004"]
orders.append("ЗА-005")
print(f"В очереди на выгрузку: {len(orders)}")
print(f"последний заказ в очереди: {orders[-1]}")
orders.remove("ЗА-002")
print(f"В очереди на выгрузку осталось : {len(orders)} ордеров") 

# Добавим "ЗА-НОВЫЙ" в начало списка
orders.insert(0, "ЗА-НОВЫЙ")
print(f"Теперь в очереди на выгрузку стало : {len(orders)} ордеров")    

# 3. Задание для списков
incoming_items = ["Стол", "Стул", "Лампа"]
incoming_items.append("Компьютер")
incoming_items.append("Кабель")
incoming_items.remove("Стул")
incoming_items.sort()

print(f"Итого к загрузке {len(incoming_items)} позиций: {', '.join(incoming_items)} ") 

print(f"Первые три товара: {incoming_items[0:3]}")
 


