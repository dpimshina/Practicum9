with open('input_3.txt', 'r', encoding='utf-8') as file:
    lines = file.readlines()

result = ''

for line in lines:
    line = line.strip()
    if line:
        result += line[0]

with open('output_3.txt', 'w', encoding='utf-8') as file:
    file.write(result)