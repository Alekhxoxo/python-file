print("Alekh Singh Panwar")
print("Roll no. - 0863CS241023")

class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    def has_passed(self):
        return self.marks >= 33

    def __str__(self):
        status = "pass" if self.has_passed() else "fail"
        return f'name :{self.name} roll : {self.roll} marks:{self.marks} has {status}'

n1 = Student('avijeet ', 27, 32)
n2 = Student('Alekh ', 28, 60)

print(n1)
print(n2)
