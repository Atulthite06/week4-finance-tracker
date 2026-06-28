from expense_manager import ExpenseManager
from file_handler import save_data, load_data
from reports import category_report, total_expense

class FinanceTracker:
    def __init__(self):
        self.manager = ExpenseManager()
        self.manager.expenses = load_data()

    def run(self):
        while True:
            print("\n1. Add Expense")
            print("2. View Expenses")
            print("3. Category Report")
            print("4. Total Expense")
            print("0. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_expense()
            elif choice == "2":
                self.view_expenses()
            elif choice == "3":
                self.show_report()
            elif choice == "4":
                self.show_total()
            elif choice == "0":
                save_data(self.manager.get_all())
                break

    def add_expense(self):
        amount = input("Amount: ")
        category = input("Category: ")
        desc = input("Description: ")

        self.manager.add_expense(amount, category, desc)
        save_data(self.manager.get_all())
        print("Expense added!")

    def view_expenses(self):
        for e in self.manager.get_all():
            print(e)

    def show_report(self):
        print(category_report(self.manager.get_all()))

    def show_total(self):
        print("Total:", total_expense(self.manager.get_all()))