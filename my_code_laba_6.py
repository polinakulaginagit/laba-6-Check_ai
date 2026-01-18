import time

def parse_line_v2(line):
    parts = line.strip().split()
    if not parts:
        return None, None
    
    surname = parts[0]
    place = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else None
    return surname, place

def main():
    t_start = time.perf_counter()
    
    results = {}
    corrupted_lines_found = 0 
    
    files = ['Lab_6_students_1.txt', 'Lab_6_students_2.txt']
    
    for filename in files:
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                for line in f:
                    if line.startswith(' ') or '  ' in line:
                        corrupted_lines_found += 1
                    
                    name, place = parse_line_v2(line)
                    if not name:
                        continue
                        
                    if name not in results:
                        results[name] = {'count': 0, 'prizes': 0}
                    
                    results[name]['count'] += 1
                    if place in [1, 2, 3]:
                        results[name]['prizes'] += 1
        except FileNotFoundError:
            print(f"File {filename} not found.")
            return

    final_output = []
    for name, data in sorted(results.items()):
        if data['count'] == 2:
            if data['prizes'] == 2: mark = '5'
            elif data['prizes'] == 1: mark = '4'
            else: mark = '3'
        else:
            mark = 'д'
        final_output.append(f"{name:15} | {mark}")

    with open('result.txt', 'w', encoding='utf-8') as f:
        f.write("\n".join(final_output))

    t_end = time.perf_counter()
    
    print("-" * 30)
    print(f"TIME: {t_end - t_start:.6f} s.")
    print(f"NOISE DETECTED: {corrupted_lines_found}")
    print(f"TOTAL STUDENTS: {len(results)}")
    print("-" * 30)

if __name__ == "__main__":
    main()