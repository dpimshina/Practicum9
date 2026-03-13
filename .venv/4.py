with open('input_4.txt', 'r', encoding='utf-8') as file:
    lines = file.readlines()

with open('output_4.txt', 'w', encoding='utf-8') as file:
    for line in lines:
        if len(line.strip()) > 20:
            file.write(line)