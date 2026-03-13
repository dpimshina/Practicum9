try:
    with open('input_6.txt', 'r', encoding='utf-8') as file:
        first_line = file.readline().strip()
        n = int(first_line)

        remaining_lines = file.readlines()

        actual_count = len(remaining_lines)

    with open('output_6.txt', 'w', encoding='utf-8') as file:
        if actual_count == n:
            file.write("YES")
        else:
            file.write("NO")

except ValueError:
    with open('output_6.txt', 'w', encoding='utf-8') as file:
        file.write("ERROR")