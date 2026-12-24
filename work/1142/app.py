class Settings:
    """Единственный объект конфигурации в однопоточном примере."""
    _instance = None
    shop = "Сервис велопроката"

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance


def regular(n):
    return 150 + 90 * (n - 1)


def express(n):
    return regular(n) + 75


class Order:
    def __init__(self, strategy):
        self.calculate = strategy
        self.listeners = []

    def subscribe(self, callback):
        self.listeners.append(callback)

    def unsubscribe(self, callback):
        self.listeners.remove(callback)

    def confirm(self, count):
        if type(count) is not int or count < 1:
            raise ValueError("Количество")
        total = self.calculate(count)
        # Снимок списка допускает подписку при обработке события.
        for callback in tuple(self.listeners):
            callback((Settings().shop, total))
        return total


def factory(kind):
    """Фабрика выбирает настройку создаваемого заказа."""
    return Order({"regular": regular, "express": express}[kind])


if __name__ == "__main__":
    order = factory("express")
    order.subscribe(print)
    order.confirm(3)
