print("Alekh Singh Panwar")
print("0863CS241023")

def add(*values, sign=1):
    sum = 0
    for a in values:
        sum = sum + a
    return sum * sign

print(add(10, 20, 30, 40, 50, 60, 70, sign=-1))

def error_log(first, *args):
    print(f'[{first}]', *args)

error_log('info', 'user login', 'wrong ip')
error_log('error', 'no database found', 'check records')
