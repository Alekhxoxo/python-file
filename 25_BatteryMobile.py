print("Alekh Singh Panwar")
print("0863CS241023")

class Battery:
    def __init__(self, mah, level=100):
        self.mah = mah
        self.level = level

    def check(self):
        if self.level <= 20:
            return "LOW BATTERY Replace"
        return "FINE"

    def __str__(self):
        return f"Battery : {self.mah} | level:{self.level}"

class Mobile:
    def __init__(self, model, mah=5000):
        self.model = model
        self.mah = Battery(mah)

    def drain(self, d=15):
        self.mah.level = self.mah.level - d
        if self.mah.level < 0:
            self.mah.level = 0

    def boost(self, b=10):
        self.mah.level = self.mah.level + b
        if self.mah.level > 100:
            self.mah.level = 100

    def __str__(self):
        return f"Model -> {self.model} and battery -> {self.mah}"

phone = Mobile('Iphone 15', 3450)
print(phone, " | ", phone.mah.check())
phone.drain(85)
print(phone, " | ", phone.mah.check())
