
# Задача 5 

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


#print(f"Сумма двух строк = {СуммаПервойСтроки + СуммаВторойСтроки} от {document['date']}")

order_sum = СуммаПервойСтроки + СуммаВторойСтроки
warehouse = "Основной склад"

if order_sum > 50000 and warehouse == "Основной склад":
    print("Доступна бесплатная доставка")
elif order_sum > 20000 and warehouse == "Основной склад":
    print("Доставка платная, но скидка 10% на доставку")
else:
    print("Только самовывоз")   

if  warehouse == "":
    print("Склад не указан!")

# Задача 2
payment_type = "Кредит"
if payment_type == "Кредит":
    print("Доставка платная")
else:    
    if order_sum > 50000 and warehouse == "Основной склад":
        print("Доступна бесплатная доставка")
    elif order_sum > 20000 and warehouse == "Основной склад":
        print("Доставка платная, но скидка 10% на доставку")
    else:
        print("Только самовывоз")   
