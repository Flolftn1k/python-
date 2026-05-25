# Простой калькулятор с историей операций

# Список для хранения истории
history = []

while True:
    print("\n=== Калькулятор ===")
    print("Выберите действие:")
    print("1. Сложение (+)")
    print("2. Вычитание (-)")
    print("3. Умножение (*)")
    print("4. Деление (/)")
    print("5. Показать историю операций")
    print("0. Выход")

    choice = input("Ваш выбор: ")

    if choice == "0":
        print("Выход из программы. Пока!")
        break
    elif choice == "5":
        print("\nИстория операций:")
        if not history:
            print("История пуста.")
        else:
            for item in history:
                print(item)
        continue

    if choice in ["1", "2", "3", "4"]:
        num1 = float(input("Введите первое число: "))
        num2 = float(input("Введите второе число: "))

        if choice == "1":
            result = num1 + num2
            operation = f"{num1} + {num2} = {result}"
        elif choice == "2":
            result = num1 - num2
            operation = f"{num1} - {num2} = {result}"
        elif choice == "3":
            result = num1 * num2
            operation = f"{num1} * {num2} = {result}"
        elif choice == "4":
            if num2 != 0:
                result = num1 / num2
                operation = f"{num1} / {num2} = {result}"
            else:
                print("Ошибка: деление на ноль!")
                continue

        print("Результат:", result)
        history.append(operation)
    else:
        print("Неверный выбор, попробуйте снова.")