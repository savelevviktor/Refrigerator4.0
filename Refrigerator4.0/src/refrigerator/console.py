from datetime import datetime
from .product import Product
from .refrigerator import Refrigerator
from .logger import get_logger

log = get_logger("console")

VALID_CATEGORIES = {"frozen", "chilled", "fresh"}
HELP = """\
Команды:
  put <имя> <категория> [ГГГГ-ММ-ДД]   — положить продукт
  take <имя>                            — достать продукт
  list                                  — показать содержимое
  temp                                  — показать температуру
  cool                                  — охладить на 1°C
  open / close                          — открыть/закрыть дверь
  help                                  — эта справка
  exit                                  — выход
"""


def parse_product(args: list[str]) -> Product:
    if len(args) < 2:
        raise ValueError("Нужно указать имя и категорию: put milk chilled")
    if len(args) > 3:
        raise ValueError("Слишком много аргументов")

    name, category = args[0], args[1]
    if not name.isidentifier():
        raise ValueError(f"Некорректное имя: '{name}' (только буквы, цифры, _)")
    if category not in VALID_CATEGORIES:
        raise ValueError(
            f"Неизвестная категория '{category}'. "
            f"Допустимо: {', '.join(VALID_CATEGORIES)}"
        )

    expires_at = None
    if len(args) == 3:
        try:
            expires_at = datetime.strptime(args[2], "%Y-%m-%d")
        except ValueError:
            raise ValueError(f"Дата '{args[2]}' не в формате ГГГГ-ММ-ДД") from None

    return Product(name, category, expires_at)


def run_console(fridge: Refrigerator):
    print(HELP)
    fridge.open()
    while True:
        try:
            raw = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nВыход.")
            break

        if not raw:
            continue

        cmd, *args = raw.split()
        cmd = cmd.lower()

        try:
            if cmd == "exit":
                break
            elif cmd == "help":
                print(HELP)
            elif cmd == "open":
                fridge.open(); print("Дверь открыта")
            elif cmd == "close":
                fridge.close(); print("Дверь закрыта")
            elif cmd == "temp":
                print(f"Температура: {fridge.temperature}°C")
            elif cmd == "cool":
                fridge.cool()
            elif cmd == "list":
                for shelf in fridge.shelves:
                    names = ", ".join(p.name for p in shelf.items) or "—"
                    print(f"  [{shelf.name}] ({shelf.min_temp}..{shelf.max_temp}°C): {names}")
            elif cmd == "put":
                product = parse_product(args)
                fridge.put(product)
                print(f"OK: {product.name} → {product.category}")
            elif cmd == "take":
                if len(args) != 1:
                    raise ValueError("Использование: take <имя>")
                p = fridge.take(args[0])
                print(f"OK: достали {p.name}")
            else:
                print(f"Неизвестная команда '{cmd}'. Введите help.")
        except (ValueError, RuntimeError, KeyError, OverflowError) as e:
            log.warning("Ошибка команды '%s': %s", raw, e)
            print(f"Ошибка: {e}")