def total_salary(path):
    total_amount = 0
    developers_count = 0
    
    try:
       with open(path, 'r', encoding='utf-8') as file:
          for line in file:
              line = line.strip()
              if not line: 
                  continue
                
                try:
                    name, salary = line.split(',')
                    total_amount += float(salary)
                    developers_count += 1
                except ValueError:
                    print(f"Помилка обробки рядка: '{line}'. Некоректний формат даних.")
        
       average_salary = total_amount / developers_count if developers_count > 0 else 0
        
        return (total_amount, average_salary)

    except FileNotFoundError:
        print(f"Помилка: Файл за шляхом '{path}' не знайдено.")
        return (0, 0)
    except Exception as e:
        print(f"Сталася непередбачена помилка: {e}")
        return (0, 0)

total, average = total_salary("salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
