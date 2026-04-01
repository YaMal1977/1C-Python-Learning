stocks = [
    {"name": "Монитор", "rem": 1}, 
    {"name": "Мышь", "rem": 10}, 
    {"name": "Клавиатура", "rem": 0}]

for stock in stocks: 
    if stock["rem"] == 0:
        print(f"Товар {stock['name']} закончился!")
    else:
        print(f"Товар {stock['name']} в наличии: {stock['rem']} шт.")    
    
# Задача 2
sales = [
      {"item": "Принтер", "price": 20000}, 
      {"item": "Сканер", "price": 12000}, 
      {"item": "Кабель", "price": 500}]  

total_sales = 0
for sale in sales:
    total_sales += sale["price"]  
    if sale["price"] > 10000:
        print(f"Крупная продажа: {sale['item']}")

print(f"Общая сумма продаж: {total_sales}")


def get_discount(amount):
    if amount > 1500:
        return 10  

    else:
        return 0
   
order_total = 20000
current_discount = get_discount(order_total)
print(f"Ваша скидка: {current_discount}%") 
          
orders = [12000, 800, 45000, 1500]
for order in orders:
    if order > 10000:
        print(f"Заказ на сумму {order} требует согласования") 
    else:
        print(f"Заказ на сумму {order} автозаполнение")   
#
#  
    count = 5
    while count > 0:
        print(f"Осталось попыток соединения с 1С : {count}")
        count -= 1
