class Smartphone:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def info(self):
        return f"{self.brand} {self.model} costs ${self.price}"

    def call(self, number):
        return f"Calling {number}..."

class GamingPhone(Smartphone):
    def __init__(self, brand, model, price, gpu):
        super().__init__(brand, model, price)
        self.__gpu = gpu

    def play_game(self, game):
        return f"Playing {game} on {self.model} with {self.__gpu} GPU"

phone1 = Smartphone("Samsung", "Galaxy S23", 999)
phone2 = GamingPhone("Asus", "ROG Phone 6", 899, "Adreno 730")

print(phone1.info())
print(phone1.call("123-456-7890"))
print(phone2.info())
print(phone2.play_game("Genshin Impact"))
