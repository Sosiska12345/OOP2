class Button:
    def render(self): pass

class WindowsButton(Button):
    def render(self): return "Кнопка для Windows"

class MacButton(Button):
    def render(self): return "Кнопка для Mac"

class ButtonFactory:
    @staticmethod
    def create(os_type):
        if os_type == "windows":
            return WindowsButton()
        else:
            return MacButton()

if __name__ == "__main__":
    btn = ButtonFactory.create("windows")
    btn2 = ButtonFactory.create("Mac")
    print(btn.render())
    print(btn2.render())