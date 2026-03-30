
class DataClass:
    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

    def __repr__(self):
        attrs = []
        for key, value in self.__dict__.items():
            attrs.append(f"{key}={value}")

        if len(attrs) > 0:
            return f"{self.__class__.__name__}({', '.join(attrs)})"
        else:
            return f"{self.__class__.__name__}()"


# Использование
if __name__ == "__main__":
    class User(DataClass):
        pass


    user = User(name="Иван", age=25, city="Москва")
    print(user)

    empty_user = User()
    print(empty_user)