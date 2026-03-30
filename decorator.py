class Tea:
    def cost(self): return 50

    def desc(self): return "Чай"


class SugarDecorator:
    def __init__(self, tea):
        self._tea = tea

    def cost(self): return self._tea.cost() + 10

    def desc(self): return self._tea.desc() + " с сахаром"


if __name__ == "__main__":
    tea = Tea()
    print(f"{tea.desc()}: {tea.cost()}₽")

    sweet_tea = SugarDecorator(tea)
    print(f"{sweet_tea.desc()}: {sweet_tea.cost()}₽")