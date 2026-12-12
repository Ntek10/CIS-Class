#M15p2.py   nick   12/11

class Car:
    def __init__(self, make, model, stickerPrice):
        self.make = make
        self.model = model
        self.stickerPrice = stickerPrice

    def getMake(self):
        return self.make

    def getModel(self):
        return self.model

    def getStickerPrice(self):
        return self.stickerPrice

    def getDiscountPrice(self):
        return self.stickerPrice * 0.90


class Sportcar(Car):
    def __init__(self, make, model, stickerPrice):
        super().__init__(make, model, stickerPrice)
        self.wheelsOption = "N"
        self.engineOption = "N"
        self.interiorOption = "N"

    def sportWheels(self, choice):
        self.wheelsOption = choice

    def sportEngine(self, choice):
        self.engineOption = choice

    def sportInterior(self, choice):
        self.interiorOption = choice

    def updatedPrice(self):
        totalPrice = self.getDiscountPrice()
        if self.wheelsOption == "Y":
            totalPrice = totalPrice + 1000.00
        if self.engineOption == "Y":
            totalPrice = totalPrice + 3000.00
        if self.interiorOption == "Y":
            totalPrice = totalPrice + 2000.00
        return totalPrice


# 1. Instantiate two Car objects
carOne = Car("Toyota", "Camry", 30000.00)
carTwo = Car("Honda", "Civic", 25000.00)

print("--- Car Objects ---")
print(carOne.getMake(), carOne.getModel(), "| Sticker:", carOne.getStickerPrice(), "| Discount:", carOne.getDiscountPrice())
print(carTwo.getMake(), carTwo.getModel(), "| Sticker:", carTwo.getStickerPrice(), "| Discount:", carTwo.getDiscountPrice())

# 2. Instantiate two Sportcar objects and test all 8 combinations
sportCarOne = Sportcar("Ford", "Mustang", 40000.00)
sportCarTwo = Sportcar("Mazda", "MX-5", 32000.00)

allOptions = ["N", "Y"]

print("\n--- Sportcar Option Combinations ---")
for currentCar in [sportCarOne, sportCarTwo]:
    print(f"\n{currentCar.getMake()} {currentCar.getModel()} (Discount Base: {currentCar.getDiscountPrice():.2f})")
    for w in allOptions:
        for e in allOptions:
            for i in allOptions:
                currentCar.sportWheels(w)
                currentCar.sportEngine(e)
                currentCar.sportInterior(i)
                print(f"Wheels={w}, Engine={e}, Interior={i} -> Updated Price: {currentCar.updatedPrice():.2f}")
