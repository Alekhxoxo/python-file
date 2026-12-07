print("Alekh Singh Panwar")
print("0863CS241023")

class Bank:
    def __init__(self, name, acc_no, bal=2000):
        self.name = name
        self.acc_no = acc_no
        self.bal = bal
        self.trans = []

    def bank_info(self):
        print('-' * 30)
        print('LENA BANK')
        print('-' * 30)
        print(f'Account Holder :{self.name}')
        print(f'Account no     :{self.acc_no}')
        print(f'Total Balance  :Rs{self.bal}')
        print('-' * 30)

    def credit(self, cr):
        self.bal = self.bal + cr
        print(f'hey {self.name} amount credited Rs {cr}')
        print(f'Total Balance is Rs {self.bal}')
        self.trans.append([cr, 'cr'])

    def debit(self, db):
        if self.bal < db:
            print('insufficient amount!!')
        else:
            self.bal = self.bal - db
            print(f'hey {self.name} amount debited Rs {db}')
            print(f'Total Balance is Rs {self.bal}')
            self.trans.append([db, 'db'])

    def passbook(self):
        print('-' * 30)
        print('PASSBOOK')
        print('-' * 30)
        print('S.No   CR/DB      Amount')
        print('-' * 30)

        i = 1
        for a, b in self.trans:
            print(f'{i}      {b}         {a}')
            i = i + 1

        print('-' * 30)
        print(f'Total Bal : Rs{self.bal}')

    def acc_type(self):
        print("Normal Bank Account")

class Saving(Bank):
    def __init__(self, name, acc_no, bal=10000, rate=5):
        super().__init__(name, acc_no, bal)
        self.rate = rate

    def interest(self):
        self.int = self.bal * self.rate
        self.bal = self.bal + self.int
        print(f'interest added : Rs{self.int}')
        self.trans.append([self.int, 'INT'])

    def acc_type(self):
        print("Saving Bank Account")

b1 = Bank('avijeet vyas', 1001, 5000)
b1.bank_info()
b1.credit(2000)
b1.credit(5000)
b1.debit(8000)
b1.credit(7000)
b1.credit(100)
b1.debit(50)
b1.passbook()
b1.acc_type()

b2 = Saving('Rohini vyas', 1002, 15000)
b2.credit(2000)
b2.credit(3000)
b2.debit(1200)
b2.interest()
b2.debit(150)
