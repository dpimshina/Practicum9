with open('input_2.txt', 'r', encoding='utf-8') as file:
    lines = file.readlines()

with open('output_2.txt', 'w', encoding='utf-8') as file:
    for line in lines:
        if line.strip().startswith('A') or line.strip().startswith('a'):
            file.write(line)