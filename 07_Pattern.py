print("Alekh Singh Panwar")
print("0863CS241023")

#~# pattern
for i in range(1, 4):
    for j in range(1, 4):
        if i == j or i > j:
            print('*', end=' ')
    print()

for i in range(1, 4):
    for j in range(1, 4):
        if i == j or i < j:
            print('*', end=' ')
    print()
