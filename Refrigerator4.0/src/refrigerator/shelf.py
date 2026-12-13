from dataclasses import dataclass, field
from .logger import get_logger

log = get_logger("shelf")


@dataclass
class Shelf:
    name: str
    capacity: int
    min_temp: int
    max_temp: int
    allowed_categories: tuple[str, ...]
    items: list = field(default_factory=list)

    def can_accept(self, product) -> tuple[bool, str]:
        if len(self.items) >= self.capacity:
            return False, f"Полка '{self.name}' переполнена"
        if product.category not in self.allowed_categories:
            return False, (
                f"Полка '{self.name}' не принимает категорию "
                f"'{product.category}' (разрешены: {self.allowed_categories})"
            )
        return True, ""

    def add(self, product):
        ok, reason = self.can_accept(product)
        if not ok:
            log.error("Отказ: %s", reason)
            raise ValueError(reason)
        self.items.append(product)
        log.debug("На полку '%s' добавлен %s", self.name, product.name)

    def remove(self, name: str):
        for i, p in enumerate(self.items):
            if p.name == name:
                removed = self.items.pop(i)
                log.debug("С полки '%s' убран %s", self.name, removed.name)
                return removed
        return None

    def temperature_ok(self, temp: int) -> bool:
        return self.min_temp <= temp <= self.max_temp


def default_shelves() -> list[Shelf]:
    return [
        Shelf("Морозильная камера", capacity=6,
              min_temp=-25, max_temp=-15,
              allowed_categories=("frozen",)),
        Shelf("Отсек для овощей", capacity=8,
              min_temp=2, max_temp=8,
              allowed_categories=("fresh", "chilled")),
        Shelf("Основная полка", capacity=6,
              min_temp=2, max_temp=6,
              allowed_categories=("chilled", "fresh", "frozen")),
    ]