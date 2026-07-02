from itertools import zip_longest as zl
from math import floor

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
        return self.output + f'Total: {self.get_balance()}'

def create_spend_chart(categories):
    # Calculate total spending (withdrawals only)
    total_spent = 0
    spending_by_category = []
    
    for category in categories:
        spent = 0
        for item in category.ledger:
            if item['amount'] < 0:
                spent += abs(item['amount'])
        spending_by_category.append(spent)
        total_spent += spent
    
    # Calculate percentages for each category
    percentages = []
    for spent in spending_by_category:
        if total_spent == 0:
            percentage = 0
        else:
            percentage = floor((spent / total_spent) * 100)
        percentages.append(percentage)
    
    # Build the bar chart
    bar_chart = 'Percentage spent by category\n'
    
    # Y-axis (from 100 to 0)
    for level in range(100, -1, -10):
        bar_chart += f'{level:>3}|'
        for percent in percentages:
            if percent >= level:
                bar_chart += ' o '
            else:
                bar_chart += '   '
        bar_chart += ' \n'
    
    # Add separator line
    bar_chart += '    ' + '-' * (len(categories) * 3 + 1) + '\n'
    
    # Add category names
    cat_names = []
    for category in categories:
        cat_names.append(category.name)

    for names in zl(*cat_names, fillvalue=" "):
        bar_chart += '     ' + "".join(f"{chars}  " for chars in names) + '\n'

    return bar_chart.rstrip('\n')


## Examples
# Creating a few categories and perform some transactions
food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(150.15, 'groceries')
food.withdraw(350.89, 'restaurant and more food for dessert')
food.withdraw(400, 'weekend barbecue')
clothing = Category('Clothing')
auto = Category('Auto')
food.transfer(50, clothing)
clothing.transfer(20, auto)
auto.withdraw(10, 'oil change')
print(food)
print(clothing)
print(auto)

balance_sheet = [food, clothing, auto]

# Creating five new Category objects with various names
education = Category('Education')
travel = Category('Travel')
hobbies = Category('Hobbies')
healthcare = Category('Healthcare')
utilities = Category('Utilities')

# Simulating a complete transaction history of expenses
# Education Transactions
education.deposit(1500, 'scholarship fund')
education.withdraw(450.50, 'textbooks and supplies')
education.withdraw(120, 'online courses')

# Travel Transactions
travel.deposit(2000, 'vacation savings')
travel.withdraw(850.75, 'round-trip flights')
travel.withdraw(400, 'hotel booking')
travel.transfer(150, hobbies)  # Shifting some travel funds to hobbies

# Hobbies Transactions
hobbies.deposit(300, 'monthly hobby budget')
hobbies.withdraw(85.99, 'art supplies')
hobbies.withdraw(600, 'expensive camera')  # This withdrawal should fail due to insufficient funds

# Healthcare Transactions
healthcare.deposit(1000, 'health savings account')
healthcare.withdraw(150, 'dental checkup')
healthcare.withdraw(45.20, 'pharmacy prescription')
healthcare.transfer(200, utilities)  # Emergency utility payment from health funds

# Utilities Transactions
utilities.deposit(500, 'monthly allocation')
utilities.withdraw(120.50, 'electricity bill')
utilities.withdraw(60, 'water bill')
utilities.withdraw(85.99, 'internet service')

# 3. Print all the created objects to view the formatted ledgers
print(education)
print(travel)
print(hobbies)
print(healthcare)
print(utilities)

# 4. Add the created instances to the balance_sheet list
# (Assuming balance_sheet was already defined in your code as a list)
balance_sheet.extend([education, travel, hobbies, healthcare, utilities])

# Optional: Print the updated spend chart to see how the new categories affect the graph
print(create_spend_chart(balance_sheet))