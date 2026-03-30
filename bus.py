class MessageBus:
    def __init__(self):
        self.handlers = {}

    def subscribe(self, event, callback):
        if event not in self.handlers:
            self.handlers[event] = [callback]
        else:
            self.handlers[event].append(callback)

    def publish(self, event, data):
        if event in self.handlers:
            for cb in self.handlers[event]:
                cb(data)


if __name__ == "__main__":
    bus = MessageBus()

    # Подписчики
    bus.subscribe("user_login", lambda d: print(f"Лог: {d} вошел"))
    bus.subscribe("user_login", lambda d: print(f"Привет, {d}!"))

    # Публикация
    bus.publish("user_login", "Алексей")