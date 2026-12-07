print("Alekh Singh Panwar")
print("0863CS241023")

class Me:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f'Name : {self.name} and age is {self.age}'

n1 = Me('avijeet vyas', 35)
print(n1)
