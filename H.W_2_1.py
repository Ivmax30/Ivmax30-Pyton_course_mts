number = input("Введите число: ")
result = int(number) % 3 != 0 and int(number) > 100 or int(number) % 2 == 0 and int(number) < 100
print(result)