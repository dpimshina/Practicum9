with open('input_8.txt', 'r', encoding='utf-8') as file:
    steps = [int(line.strip()) for line in file.readlines()]

days_in_months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
monthly_averages = []
current_day = 0

for days in days_in_months:
    month_steps = steps[current_day:current_day + days]
    average = sum(month_steps) / len(month_steps)
    monthly_averages.append(average)
    current_day += days

with open('output_8.txt', 'w', encoding='utf-8') as file:
    for avg in monthly_averages:
        file.write(str(avg) + '\n')