print("Alekh Singh Panwar")
print("0863CS241023")

def show(menu):
    print('-' * 20)
    print('FOOD ITEMS RATE LIST')
    print('-' * 20)
    for a, b in menu.items():
        print(f'{a} --> Rs {b}')
    print('-' * 20)
    print('exit --> to finish order')

def order(menu):
    total = 0  #~# sum
    order_list = {}

    while True:
        item = input('select food from main menu :')
        if item == "exit":
            break
        if item not in menu:
            print('sorry item not found')
            continue

        qty = int(input('enter quantity :'))
        amount = menu[item] * qty

        if item in order_list:
            order_list[item]['qty'] += qty
            order_list[item]['amount'] += amount
        else:
            order_list[item] = {'qty': qty, 'amount': amount}

        print('added successfully')
        total = total + amount

    print('-' * 20)
    print('BILL')
    print('-' * 20)

    for a, b in order_list.items():
        print(f"{a} | qty: {b['qty']} | amount : Rs {b['amount']}")
    print('-' * 20)
    print('Total amount Rs :', total)
    print('-' * 20)
    print('visit again')
    print('-' * 20)

def main_menu():
    menu = {
        'samosa': 20,
        'kachori': 20,
        'poha': 15,
        'tea': 10,
        'coffee': 30,
        'jalebi': 50,
        'vada': 25,
        'ice-cream': 45
    }
    show(menu)
    order(menu)

main_menu()
