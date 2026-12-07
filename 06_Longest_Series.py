print("Alekh Singh Panwar")
print("0863CS241023")

num = int(input('enter a number :'))
digit = str(num)
count = 1
long = 1

for i in range(1, len(digit)):
    if int(digit[i]) == int(digit[i - 1]) + 1:
        count = count + 1
    else:
        count = 1

    if count > long:
        long = count

print(long)
