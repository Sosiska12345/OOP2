class DollarService():
    def __init__(self,value):
        self.value=value
    def get_usd(self):
        return self.value


class EuroClient:
    def get_eur(self): pass


class DollarToEuroAdapter(EuroClient):
    def __init__(self, dollar_service):
        self.dollar = dollar_service

    def get_eur(self):
        usd = self.dollar.get_usd()
        return usd * 0.87  # Конвертация


if __name__ == "__main__":
    dollar_service = DollarService(100)
    adapter = DollarToEuroAdapter(dollar_service)
    print(f"{adapter.get_eur()} EUR")