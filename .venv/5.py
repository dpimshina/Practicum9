try:
    with open('input_5.txt', 'r', encoding='utf-8') as file:
        num1 = int(file.readline().strip())
        num2 = int(file.readline().strip())
        num3 = int(file.readline().strip())

    result = num1 / num2 + num3

    with open('output_5.txt', 'w', encoding='utf-8') as file:
        file.write(str(result))

except ValueError:
    with open('output_5.txt', 'w', encoding='utf-8') as file:
        file.write("Ошибка: введены некорректные данные")

except ZeroDivisionError:
    with open('output_5.txt', 'w', encoding='utf-8') as file:
        file.write("Ошибка: деление на ноль")