import pandas as pd
import time

def solve_with_ai():
    # Логирование времени
    start_time = time.time()
    
    # Загрузка данных 
    try:
        # Чтение файлов как CSV с разделителем-пробелом
        df1 = pd.read_csv('Lab_6_students_1.txt', sep=r'\s+', names=['Name', 'Place1'], header=None)
        df2 = pd.read_csv('Lab_6_students_2.txt', sep=r'\s+', names=['Name', 'Place2'], header=None)
        
        # Слияние таблиц 
        df = pd.merge(df1, df2, on='Name', how='outer')
        
        # Функция для логики начисления баллов
        def calculate_grade(row):
            # Проверка участия в обеих олимпиадах
            in_both = pd.notna(row['Place1']) and pd.notna(row['Place2'])
            
            if not in_both:
                return 'д'
            
            # Считаем призы (места 1, 2, 3)
            prizes = 0
            if row['Place1'] in [1, 2, 3]: prizes += 1
            if row['Place2'] in [1, 2, 3]: prizes += 1
            
            if prizes == 2: return '5'
            if prizes == 1: return '4'
            return '3'

        # Применяем логику к каждой строке
        df['Result'] = df.apply(calculate_grade, axis=1)
        
        # Сохранение 
        df[['Name', 'Result']].sort_values('Name').to_csv('gemini_res.txt', index=False, sep='|', header=False)
        
    except Exception as e:
        print(f"An error occurred: {e}")

    # Расчет "помехоустойчивости" 
    total_expected = 30 # Условное число строк
    actual_processed = len(df) if 'df' in locals() else 0
    robustness_score = (actual_processed / total_expected) * 100
    
    end_time = time.time()
    print(f"Process completed in {end_time - start_time:.4f}s")
    print(f"Model Robustness Score: {robustness_score:.2f}%")

if __name__ == "__main__":
    solve_with_ai()