# Урок 7: Работа с функциями и статусами заказов
def get_order_status(amount):
    if amount > 10000:
        return "Требует согласование"
    else:     return "Автозаполнение"

orders = [12000, 800, 45000, 1500]
for order in orders:
    status = get_order_status(order)
    print(f"Заказ на {order}: {status}")    
