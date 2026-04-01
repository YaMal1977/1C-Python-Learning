# Создаем (или перезаписываем) файл log.txt
with open("log.txt", "w", encoding="utf-8") as file:
    file.write("Запуск обмена с 1С...\n")
    file.write("Обработано 10 заказов.\n")
    file.write("Ошибок: 0.")

print("Файл успешно записан!")