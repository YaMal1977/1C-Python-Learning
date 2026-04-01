# 1. Строки
partner_name  = "ООО Поставщик"
debt_amount = 5000.75
amount = 2000.00

is_blocked = True



print(f"Контрагент: {partner_name}  Долг: {debt_amount}")



print(f"Контрагент {partner_name} оплатил {amount}, остаток долга: {debt_amount-amount}")