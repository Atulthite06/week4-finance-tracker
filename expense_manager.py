from expense import Expense

class ExpenseManager:
    def __init__(self):
        self.expenses = []

    def add_expense(self, amount, category, description):
        expense = Expense(amount, category, description)
        self.expenses.append(expense)

    def get_all(self):
        return [e.to_dict() for e in self.expenses]

    def search_by_category(self, category):
        return [e.to_dict() for e in self.expenses if e.category == category]