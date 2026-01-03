class Expense:
    def __init__(self, category, amount):
        self.category = category
        self.amount = amount


class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, category, amount):
        expense = Expense(category, amount)
        self.expenses.append(expense)

    def total_expense(self):
        total = 0
        for expense in self.expenses:
            total = total + expense.amount
        return total

    def category_totals(self):
        totals = {}

        for expense in self.expenses:
            if expense.category in totals:
                totals[expense.category] += expense.amount
            else:
                totals[expense.category] = expense.amount

        return totals

    def max_category(self):
        totals = self.category_totals()

        if len(totals) == 0:
            return None, 0

        max_category = None
        max_amount = 0

        for category, amount in totals.items():
            if amount > max_amount:
                max_amount = amount
                max_category = category

        return max_category, max_amount

    def display(self):
        print("Harcama Listesi:")
        for expense in self.expenses:
            print(f"{expense.category}: {expense.amount}₺")

        print("-" * 30)
        print(f"Toplam harcama: {self.total_expense()}₺")

        category, amount = self.max_category()
        if category:
            print(f"En çok harcama: {category} ({amount}₺)")


tracker = ExpenseTracker()

tracker.add_expense("Yemek", 120)
tracker.add_expense("Kitap", 80)
tracker.add_expense("Yemek", 50)

tracker.display()
