value_rub = input("Введите сумму в рублях для конвертации: ")
dollar = 77.52
bad_value = int(value_rub) < 1000
money = int(value_rub) / dollar
if bad_value:
    print("У вас недостаточно денег для совершения операции")
else :
    print("Вы можете получить: ", money)
