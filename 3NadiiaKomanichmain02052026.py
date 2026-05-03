# Створення віртуального оточення
python -m venv venv

# Активація (Windows)
venv\Scripts\activate
# Активація (macOS/Linux)
source venv/bin/activate

# Встановлення бібліотеки colorama
pip install colorama
import sys
from pathlib import Path
from colorama import Fore, Style, init

# Ініціалізація colorama (автоматичне скидання кольору після кожного print)
init(autoreset=True)

def visualize_directory_structure(path: Path, indent: str = ""):
    """
    Рекурсивно виводить структуру директорії.
    Директорії виділяються синім кольором, файли - зеленим.
    """
    try:
        # Отримуємо відсортований список вмісту (спочатку папки, потім файли)
        items = sorted(path.iterdir(), key=lambda x: (x.is_file(), x.name.lower()))
        
        for i, item in enumerate(items):
            # Визначаємо, чи є елемент останнім у списку для красивого малювання гілок
            is_last = (i == len(items) - 1)
            char = "┗ " if is_last else "┣ "
            
            if item.is_dir():
                # Виводимо назву директорії синім кольором
                print(f"{indent}{char}{Fore.BLUE}{item.name}/")
                
                # Рекурсивний виклик для піддиректорії
                new_indent = indent + ("  " if is_last else "┃ ")
                visualize_directory_structure(item, new_indent)
            else:
                # Виводимо назву файлу зеленим кольором
                print(f"{indent}{char}{Fore.GREEN}{item.name}")
                
    except PermissionError:
        print(f"{indent}{Fore.RED}![Доступ заборонено]")

def main():
    # Перевірка наявності аргументу командного рядка
    if len(sys.argv) < 2:
        print(f"{Fore.YELLOW}Використання: python hw03.py /шлях/до/директорії")
        return

    # Формуємо об'єкт шляху
    target_path = Path(sys.argv[1])

    # Перевірка на існування та чи це директорія
    if not target_path.exists():
        print(f"{Fore.RED}Помилка: Шлях '{target_path}' не існує.")
        return
    
    if not target_path.is_dir():
        print(f"{Fore.RED}Помилка: '{target_path}' не є директорією.")
        return

    # Початок виводу
    print(f"{Fore.MAGENTA}📦 {target_path.name}")
    visualize_directory_structure(target_path)

if __name__ == "__main__":
    main()
