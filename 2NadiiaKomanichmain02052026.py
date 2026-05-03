def get_cats_info(path):
    try:
       with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                
                if not line:
                    continue
                
                try:
                   cat_id, name, age = line.split(',')
                    
                    cat_dict = {
                        "id": cat_id,
                        "name": name,
                        "age": age
                    }
                    
                    cats_list.append(cat_dict)
                    
                except ValueError:
                    print(f"Помилка: Рядок має неправильний формат: '{line}'")
                    continue
                    
    except FileNotFoundError:
        print(f"Помилка: Файл за шляхом '{path}' не знайдено.")
        return []
    except Exception as e:
        print(f"Виникла непередбачена помилка: {e}")
        return []
        
    return cats_list

if __name__ == "__main__":
    cats_info = get_cats_info("cats_file.txt")
    print(cats_info)
    pass