class PaymentStrategy:
    def pay(self, amount): pass

class CardPayment(PaymentStrategy):
    def pay(self, amount): print(f"Оплачено {amount}₽ картой")

class CashPayment(PaymentStrategy):
    def pay(self, amount): print(f"Оплачено {amount}₽ наличными")

class Order:
    def __init__(self, strategy): self.strategy = strategy
    def checkout(self, amount): self.strategy.pay(amount)

if __name__ == "__main__":
    order = Order(CashPayment())
    order.checkout(1500)
    order2 = Order(CardPayment())
    order2.checkout(1200)