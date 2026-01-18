import time

def process_olympiad_results():
    start_time = time.time()
    
    # Переменные для расчета помехоустойчивости
    total_lines = 0
    noise_detected = 0
    
    # Чтение данных из первого файла
    students1 = {}
    try:
        with open("Lab_6_students_1.txt", "r", encoding="utf-8") as file:
            for line in file:
                total_lines += 1
                # Детекция шума: проверяем на лишние пробелы до очистки strip()
                if line.startswith(' ') or '  ' in line:
                    noise_detected += 1
                
                line = line.strip()
                if line:
                    parts = line.split()
                    surname = parts[0]
                    if len(parts) > 1 and parts[1] in ['1', '2', '3']:
                        students1[surname] = parts[1]
                    else:
                        students1[surname] = None
    except FileNotFoundError:
        print("Файл Lab_6_students_1.txt не найден")
        return
    
    # Чтение данных из второго файла
    students2 = {}
    try:
        with open("Lab_6_students_2.txt", "r", encoding="utf-8") as file:
            for line in file:
                total_lines += 1
                # Детекция шума
                if line.startswith(' ') or '  ' in line:
                    noise_detected += 1
                
                line = line.strip()
                if line:
                    parts = line.split()
                    surname = parts[0]
                    if len(parts) > 1 and parts[1] in ['1', '2', '3']:
                        students2[surname] = parts[1]
                    else:
                        students2[surname] = None
    except FileNotFoundError:
        print("Файл Lab_6_students_2.txt не найден")
        return
    
    all_students = set(students1.keys()) | set(students2.keys())
    
    results = []
    for student in sorted(all_students):
        participated1 = student in students1
        participated2 = student in students2
        place1 = students1.get(student)
        place2 = students2.get(student)
        
        if participated1 and participated2:
            if place1 is not None and place2 is not None:
                grade = "5"
            elif (place1 is not None and place2 is None) or (place1 is None and place2 is not None):
                grade = "4"
            else:
                grade = "3"
        else:
            grade = "д"
        
        results.append(f"{student:15} | {grade}")
    
    try:
        with open("ds_res.txt", "w", encoding="utf-8") as file:
            for result in results:
                file.write(result + "\n")
        print(f"Результаты успешно сохранены в файл ds_res.txt")
    except IOError as e:
        print(f"Ошибка при записи файла: {e}")
    
    end_time = time.time()
    execution_time = end_time - start_time

    # Расчет помехоустойчивости
    robustness = ((total_lines - noise_detected) / total_lines * 100) if total_lines > 0 else 0
    
    print("-" * 40)
    print(f"Время выполнения программы: {execution_time:.6f} секунд")
    print(f"Обнаружено строк с шумом: {noise_detected}")
    print(f"Помехоустойчивость (Robustness): {robustness:.2f}%")
    print("-" * 40)
    
    return execution_time

if __name__ == "__main__":
    process_olympiad_results()