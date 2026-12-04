from pathlib import Path
from runpy import run_path

# Читаем исходный файл напрямую, чтобы кэш Python не влиял на bisect.
сложить = run_path(str(Path(__file__).with_name("калькулятор.py")))["сложить"]
результат = сложить(2, 3)
if результат != 5:
    print(f"ОШИБКА: ожидалось 5, получено {результат}")
    raise SystemExit(1)
print("УСПЕХ: 2 + 3 = 5")
