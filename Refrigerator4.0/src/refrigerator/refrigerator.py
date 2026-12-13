from .logger import get_logger
from .shelf import Shelf, default_shelves

log = get_logger("refrigerator")


class Refrigerator:
    def __init__(self, shelves: list[Shelf] | None = None):
        self.shelves = shelves if shelves is not None else default_shelves()
        self.temperature = 4
        self.is_open = False
        log.info(
            "Холодильник инициализирован: полок=%d, температура=%d°C",
            len(self.shelves), self.temperature,
        )

    def open(self):
        if self.is_open:
            log.debug("Дверь уже открыта")
        else:
            self.is_open = True
            log.info("Дверь открыта")

    def close(self):
        if not self.is_open:
            log.debug("Дверь уже закрыта")
        else:
            self.is_open = False
            log.info("Дверь закрыта")

    def _find_shelf_for(self, product) -> Shelf:
        """Ищет первую полку, которая готова принять продукт."""
        reasons = []
        for shelf in self.shelves:
            ok, reason = shelf.can_accept(product)
            if ok:
                log.debug(
                    "Для %s выбрана полка '%s'", product.name, shelf.name,
                )
                return shelf
            reasons.append(reason)
        log.error(
            "Нет подходящей полки для %s: %s",
            product.name, "; ".join(reasons),
        )
        raise OverflowError(f"Нет места для '{product.name}'")

    def put(self, product):
        if not self.is_open:
            log.error(
                "Попытка положить '%s' при закрытой двери", product.name,
            )
            raise RuntimeError("Дверь закрыта")

        log.debug("Кладём %r", product)
        shelf = self._find_shelf_for(product)
        shelf.add(product)
        log.info("[put] %s → %s", product.name, shelf.name)

    def take(self, name: str):
        if not self.is_open:
            log.error("Попытка достать '%s' при закрытой двери", name)
            raise RuntimeError("Дверь закрыта")

        log.debug("Ищем '%s' на полках", name)
        for shelf in self.shelves:
            product = shelf.remove(name)
            if product is not None:
                log.info("[take] %s ← %s", name, shelf.name)
                return product

        log.warning("Продукт '%s' не найден ни на одной полке", name)
        raise KeyError(f"Продукт '{name}' не найден")

    def cool(self):
        self.temperature -= 1
        log.info("[temp] %d°C", self.temperature)
        for shelf in self.shelves:
            if not shelf.temperature_ok(self.temperature):
                log.warning(
                    "Полка '%s' вне диапазона (%d..%d°C), сейчас %d°C",
                    shelf.name, shelf.min_temp, shelf.max_temp,
                    self.temperature,
                )

    def list_items(self) -> dict[str, list[str]]:
        """Возвращает содержимое по полкам — удобно для логов и консоли."""
        result = {
            shelf.name: [p.name for p in shelf.items]
            for shelf in self.shelves
        }
        log.debug("Содержимое холодильника: %s", result)
        return result