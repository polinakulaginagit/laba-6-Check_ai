import time

start_time = time.perf_counter()

# Глобальные переменные для учета помехоустойчивости
total_lines_processed = 0
noisy_lines_found = 0

def read_olympiad(filename):
    global total_lines_processed, noisy_lines_found
    """
    Возвращает словарь:
    фамилия -> True (есть призовое место) / False (нет)
    """
    data = {}
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            total_lines_processed += 1
            
            # Проверка на "шум" (лишние пробелы в начале или двойные пробелы)
            if line.startswith(' ') or '  ' in line:
                noisy_lines_found += 1
                
            parts = line.strip().split()
            if not parts:
                continue
                
            surname = parts[0]
            has_prize = len(parts) > 1  # есть цифра 1, 2 или 3
            data[surname] = has_prize
    return data

# Чтение данных из файлов
olymp1 = read_olympiad("Lab_6_students_1.txt")
olymp2 = read_olympiad("Lab_6_students_2.txt")

# Все студенты
all_students = sorted(set(olymp1.keys()) | set(olymp2.keys()))

# Формирование результата
with open("gpt_res.txt", "w", encoding="utf-8") as result_file:
    for student in all_students:
        in_1 = student in olymp1
        in_2 = student in olymp2

        if in_1 and in_2:
            # Складываем True/False как 1/0
            prizes = int(olymp1[student]) + int(olymp2[student])
            if prizes == 2:
                grade = "5"
            elif prizes == 1:
                grade = "4"
            else:
                grade = "3"
        else:
            grade = "д"

        result_file.write(f"{student:15} | {grade}\n")

end_time = time.perf_counter()

# Расчет помехоустойчивости
robustness = ((total_lines_processed - noisy_lines_found) / total_lines_processed * 100) if total_lines_processed > 0 else 0

print("-" * 40)
print(f"Время выполнения программы: {end_time - start_time:.6f} секунд")
print(f"Обнаружено строк с шумом: {noisy_lines_found}")
print(f"Помехоустойчивость алгоритма: {robustness:.2f}%")
print("-" * 40)