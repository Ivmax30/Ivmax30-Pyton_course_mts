products = []

while True:
    question = input("Добавить продукт? (да/нет) ")
    if question.lower() == "нет":
        if not products:
            print("Жаль, что вы ничего не купили! Ждём вас в следующий раз!")
            break
        else:
            break

    name = input("Введите название продукта: ")
    quantity = int(input("Введите количество: "))
    price = int(input("Введите цену: "))
    products.append([name, quantity, price])

if products:
    print('\nИП Свободные цены')
    print("Название            Количество  Цена")
    total_sum = 0
    for product in products:
        print(f"{product[0]:<19} {product[1]:<11} {product[2]:<7}")
        total_sum += product[1] * product[2]
    print("Итого: ", total_sum, "рублей")
    print('Спасибо за покупку!')