"""Точка входа приложения «Холодильник»."""

from .logger import setup_logging, get_logger
from .refrigerator import Refrigerator
from .product import Product

log = get_logger("main")


def main():
    setup_logging()
    log.info("=== Запуск приложения «Холодильник» ===")

    try:
        fridge = Refrigerator()
        log.debug("Холодильник создан, полок: %d", len(fridge.shelves))

        fridge.open()
        fridge.put(Product("milk", "chilled"))
        fridge.put(Product("meat", "frozen"))
        fridge.put(Product("carrot", "fresh"))
        fridge.close()

        for _ in range(3):
            fridge.cool()

        fridge.open()
        milk = fridge.take("milk")
        fridge.close()

        log.info("Достали: %s", milk.name)
        print(f"Достали: {milk.name}")

    except (RuntimeError, OverflowError, KeyError, ValueError) as e:
        log.error("Ошибка выполнения: %s", e)
        print(f"Ошибка: {e}")
    except Exception:
        log.exception("Непредвиденная ошибка")
        raise
    finally:
        log.info("=== Завершение работы приложения ===")


if __name__ == "__main__":
    main()