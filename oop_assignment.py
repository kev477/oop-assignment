# Assignment 1: Design Your Own Class (Smartphone Example)

class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.__battery = 100   # private attribute (encapsulation)

    def use(self, hours):
        """Simulate using the phone (battery drains)."""
        self.__battery -= hours * 10
        if self.__battery < 0:
            self.__battery = 0
        print(f"{self.model} used for {hours}h. Battery: {self.__battery}%")

    def charge(self):
        """Recharge the phone battery to 100%"""
        self.__battery = 100
        print(f"{self.model} is fully charged! 🔋")

    def get_battery(self):
        """Getter method to check battery level"""
        return self.__battery


# Inheritance Example: GamingSmartphone
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)  # inherit Smartphone
        self.gpu = gpu

    def play_game(self, game):
        print(f"🎮 Playing {game} on {self.model} with {self.gpu} GPU!")
        self.use(2)  # gaming drains battery faster


# Testing Assignment 1
phone1 = Smartphone("Apple", "iPhone 14", "128GB")
gaming_phone = GamingSmartphone("Asus", "ROG Phone 6", "256GB", "Adreno 730")

print("\n--- Smartphone Tests ---")
phone1.use(3)
phone1.charge()

print("\n--- Gaming Smartphone Tests ---")
gaming_phone.play_game("PUBG")
print("Battery left:", gaming_phone.get_battery())


# Assignment 2: Polymorphism Challenge
print("\n--- Polymorphism Challenge ---")

class Car:
    def move(self):
        print("🚗 Driving on the road")

class Plane:
    def move(self):
        print("✈️ Flying in the sky")

class Boat:
    def move(self):
        print("🚤 Sailing on the water")

# Test polymorphism with a list of vehicles
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()

