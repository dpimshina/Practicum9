with open('input_1.txt', 'r', encoding='utf-8') as file:
    text = file.read()

result = text.upper()

with open('output_1.txt', 'w', encoding='utf-8') as file:
    file.write(result)