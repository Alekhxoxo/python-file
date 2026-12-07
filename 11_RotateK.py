print("Alekh Singh Panwar")
print("0863CS241023")

list = [5, 6, 7, 4, 2, 3, 5, 8, 4]

k = int(input('enter k rotate:'))

#~* what if k is greater than length
k = k % len(list)

print(list)

list1 = list[-k:] + list[:-k]
print(list1)
