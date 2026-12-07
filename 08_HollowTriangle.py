print("Alekh Singh Panwar")
print("0863CS241023")

r = int(input('enter rows :'))
c = int(input('enter column :'))

for i in range(r):
    for j in range(c):
        if i == j or j == 0 or i == r - 1:
            print('*', end=' ')
        else:
            print(' ', end=" ")
    print()
