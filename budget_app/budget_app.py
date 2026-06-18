class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description = ''):
        self.amount = amount
        self.description = description
        self.ledger.append({'amount': self.amount, 'description': self.description})

    def withdraw(self, amount, description = ''):
        self.amount = amount
        self.description = description
        if self.check_funds(self.amount):
            self.ledger.append({'amount': -self.amount, 'description': self.description})
            return True
        else:
            return False

    def get_balance(self):
        self.amounts = []
        for item in self.ledger:
            self.amounts.append(item['amount'])
        return sum(self.amounts)

    def transfer(self, amount, category):
        self.amount = amount
        if self.check_funds(self.amount):
            self.withdraw(self.amount, f'Transfer to {category.name}')
            category.deposit(self.amount, f'Transfer from {self.name}')
            return True
        else:
            return False

    def check_funds(self, amount):
        self.amount = amount
        if self.amount > self.get_balance():
            return False
        else:
            return True

    def __str__(self):
        self.output = f'{self.name:*^30}\n'
        for item in self.ledger:
            self.output += f'{item["description"][:23]:<23}{item["amount"]:7.2f}\n'
        return self.output + f'Total: {self.get_balance()}\n'

def create_spend_chart(categories):
    bar_chart = 'Percentage spent by category\n'


food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')
clothing = Category('Clothing')
food.transfer(50, clothing)
print(food)