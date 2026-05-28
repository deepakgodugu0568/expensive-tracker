import datetime


# ------------------ Expense Class ------------------
class Expense:
    def __init__(self, amount, date, category, description):
        self.amount = amount
        self.date = date
        self.category = category
        self.description = description


# ------------------ Base Class ------------------
class BaseTracker:
    def __init__(self):
        self.budget_limit = 0
        self.currency_symbol = ""

    def safe_input(self, prompt):
        try:
            return input(prompt)
        except EOFError:
            print("\nNo more input. Exiting safely.")
            exit()

    def select_currency(self):
        print("\n===== Currency Selection =====")
        print("1. Rupees (₹)")
        print("2. Dollars ($)")

        choice = self.safe_input("Enter choice (1/2): ")

        if choice == "1":
            self.currency_symbol = "₹"
        elif choice == "2":
            self.currency_symbol = "$"
        else:
            self.currency_symbol = "₹"

        print(f"Selected Currency: {self.currency_symbol}")

    def set_budget(self):
        while True:
            try:
                budget = float(self.safe_input(
                    f"Set your monthly budget ({self.currency_symbol}): "))
                if budget <= 0:
                    print("\nBudget cannot be zero or negative.")
                    continue
                self.budget_limit = budget
                break
            except ValueError:
                print("\nPlease enter a valid number.")

        print(f"\nEntered Budget: {self.currency_symbol}{self.budget_limit}")


# ------------------ Child Class ------------------
class ExpenseTracker(BaseTracker):

    CATEGORIES = [
        "Food",
        "Travel",
        "Books",
        "Groceries",
        "Monthly Bills",
        "Household Expenses"
    ]

    def __init__(self):
        super().__init__()
        self.expenses = []

    def add_expense(self):
        print("\n===== Add New Expense =====")

        for i, cat in enumerate(self.CATEGORIES, 1):
            print(f"{i}. {cat}")

        try:
            cat_choice = int(self.safe_input("Enter category number: "))
            if cat_choice < 1 or cat_choice > len(self.CATEGORIES):
                print("Invalid category.")
                return
        except ValueError:
            print("Invalid input.")
            return

        category = self.CATEGORIES[cat_choice - 1]
        print(f"\nSelected Category: {category}")

        try:
            amount = float(self.safe_input(
                f"Enter amount ({self.currency_symbol}): "))
            if amount <= 0:
                print("Amount cannot be zero or negative.")
                return
        except ValueError:
            print("Invalid amount.")
            return

        print(f"Entered Amount: {self.currency_symbol}{amount}")

        date_input = self.safe_input("Enter date (YYYY-MM-DD): ")
        try:
            datetime.datetime.strptime(date_input, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format.")
            return

        print(f"Entered Date: {date_input}")

        description = self.safe_input("Enter description: ")
        print(f"Entered Description: {description}")

        expense = Expense(amount, date_input, category, description)
        self.expenses.append(expense)

        print("\nExpense Saved Successfully.")

        self.check_budget_alert()

    def view_expenses(self):
        if not self.expenses:
            print("\nNo expenses recorded.")
            return

        print("\n========== All Expenses ==========")

        for i, exp in enumerate(self.expenses, 1):
            print(f"\nExpense Number: {i}")
            print(f"Date: {exp.date}")
            print(f"Category: {exp.category}")
            print(f"Amount: {self.currency_symbol}{exp.amount}")
            print(f"Description: {exp.description}")

        total = sum(exp.amount for exp in self.expenses)
        print(f"\nTotal Spent: {self.currency_symbol}{total}")

    def edit_expense(self):
        if not self.expenses:
            print("\nNo expenses to edit.")
            return

        self.view_expenses()

        try:
            index = int(self.safe_input(
                "Enter expense number to edit: ")) - 1
            if not 0 <= index < len(self.expenses):
                print("Invalid selection.")
                return
        except ValueError:
            print("Invalid input.")
            return

        selected_expense = self.expenses[index]

        print(f"Selected Expense Number: {index + 1}")
        print(f"Selected Category: {selected_expense.category}")

        try:
            new_amount = float(self.safe_input("Enter new amount: "))
            if new_amount < 0:
                print("Amount cannot be negative.")
                return
        except ValueError:
            print("Invalid amount.")
            return

        self.expenses[index].amount = new_amount
        print(f"Updated Amount: {self.currency_symbol}{new_amount}")

        self.check_budget_alert()

    def check_budget_alert(self):
        total = sum(exp.amount for exp in self.expenses)

        print("\n===== Budget Status =====")
        print(f"Budget Limit: {self.currency_symbol}{self.budget_limit}")
        print(f"Total Spent: {self.currency_symbol}{total}")

        if total > self.budget_limit:
            print("Status: Budget Exceeded")
        elif total > 0.9 * self.budget_limit:
            print("Status: Near Budget Limit")
        else:
            print("Status: Within Budget")
        

    def category_analysis(self):
        if not self.expenses:
            print("\nNo expenses to analyze.")
            return

        category_totals = {cat: 0 for cat in self.CATEGORIES}

        for exp in self.expenses:
            category_totals[exp.category] += exp.amount

        print("\n===== Category-wise Analysis =====")

        for cat, total in category_totals.items():
            print(f"{cat}: {self.currency_symbol}{total}")

        most = max(category_totals, key=category_totals.get)
        least = min(category_totals, key=category_totals.get)

        print(f"Highest Spending Category: {most}")
        print(f"Lowest Spending Category: {least}")

    def run(self):
        self.select_currency()
        self.set_budget()
        

        while True:
            print("\n========== Monthly Expense Tracker ==========")
            print("1. Add Expense")
            print("2. Edit Expense")
            print("3. View Expenses")
            print("4. Category-wise Analysis")
            print("5. Exit")

            choice = self.safe_input("Enter choice: ")
           
            print(f"\nSelected Menu Option:{choice}")

            if choice == "1":
                self.add_expense()
            elif choice == "2":
                self.edit_expense()
            elif choice == "3":
                self.view_expenses()
            elif choice == "4":
                self.category_analysis()
            elif choice == "5":
                print("Exiting Program.")
                break
            else:
                print("Invalid choice.")


# ------------------ Main ------------------
if __name__ == "__main__":
    tracker = ExpenseTracker()
    tracker.run()