import os

if not os.path.exists('simple'):
    os.mkdir('simple')

with open('input_9.txt', 'r', encoding='utf-8') as file:
    lines = file.readlines()

with open(os.path.join('simple', 'output_9.txt'), 'w', encoding='utf-8') as file:
    for index, line in enumerate(lines):
        if (index + 1) % 2 == 0:
            file.write(line)