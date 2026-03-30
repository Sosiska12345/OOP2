class Light:
    def on(self): print("Свет включен")

    def off(self): print("Свет выключен")


class Command:
    def __init__(self, light): self.light = light

    def execute(self): pass


class OnCommand(Command):
    def execute(self): self.light.on()


class OffCommand(Command):
    def execute(self): self.light.off()


class Remote:
    def __init__(self): self.command = None

    def set_command(self, cmd): self.command = cmd

    def press(self): self.command.execute()


if __name__ == "__main__":
    light = Light()
    remote = Remote()

    remote.set_command(OnCommand(light))
    remote.press()

    remote.set_command(OffCommand(light))
    remote.press()