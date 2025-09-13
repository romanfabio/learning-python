# Bank

class BankAccount:

    owner: str

    balance: float

    def __init__(self, owner: str, initial_balance: float = 0):
        if initial_balance < 0.0:
            raise ValueError("initial_balance must be greater or equal to zero")

        self.owner = owner
        self.balance = initial_balance

    def deposit(self, amount: float):
        self.balance += amount

    def withdrawal(self, amount: float):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        
        self.balance -= amount

    def __str__(self):
        return f"Bank Account [owner={self.owner} , balance={self.balance}]"
    


print('Welcome to Bank')
owner = input('What''s your name? ')
account = BankAccount(owner)

while True:
    action = input('Enter operation: ')
    action = action.split(' ')
    try:
        match action[0]:
            case 'balance':
                print(f'balance: {account.balance}')
            case 'deposit':
                amount = float(action[1])
                account.deposit(amount)
            case 'withdrawal':
                amount = float(action[1])
                account.withdrawal(amount)
            case 'exit':
                break
    except Exception as e:
        print(e)