with open('input_7.txt', 'r', encoding='utf-8') as file:
    lines = file.readlines()

filtered_lines = []

for line in lines:
    if line.strip() != '100':
        filtered_lines.append(line)

with open('input_7.txt', 'w', encoding='utf-8') as file:
    file.writelines(filtered_lines)