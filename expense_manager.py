from expense import Expense

class ExpenseManager:                    # this is the blueprint it defines what data and actions something can have
    def __init__(self):                  # Data(attributes)   | self refers to the current object of the class "." is the attribute to access operator | we can access attriubte using self even when the method is not active | We can access an object's attributes using self from any instance method of that class, even if the method that originally created or assigned those attributes is no longer executing.
        self.expenses = [] # stores all expense objects
        self.next_id = 1   # keeps track of the next available id

    # actions(methods) - add_expense etc are all methods or actions 
    # 1st method :- add an expense

    def add_expense(self, title, amount, category, date, description):

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        expense = Expense(
            title,
            amount,
            category,
            date,
            description,
            self.next_id
        )

        self.expenses.append(expense)
        self.next_id += 1

        return expense

    def view_expenses(self):
        return self.expenses.copy()    # copy because external code cannot accidently modify the main managers list

    def get_expense(self, expense_id):

        for expense in self.expenses:
            if expense.expense_id == expense_id:
                return expense

        return None

    def update_expense(self,expense_id,title=None,amount=None,category=None,date=None,description=None):

        expense = self.get_expense(expense_id)

        if expense is None:
            return None

        if amount is not None and amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        if title is not None:
            expense.title = title

        if amount is not None:
            expense.amount=amount

        if category is not None:
            expense.category = category

        if date is not None:
            expense.date = date

        if description is not None:
            expense.description = description

        return expense   # here there is nothing for user input because this is just function which is business logic , the user interaction will be handled in main.py
    

    def delete_expense(self,expense_id):

        expense = self.get_expense(expense_id)

        if expense_id is None:
            return False

        self.expenses.remove(expense)

        return True

    def calculate_expenditure(self):

        total = 0

        for expense in self.expenses:
            total += expense.amount

        return total

    def filter_by_category(self,category):

        filtered_expenses = []

        for expense in self.expenses:
            if expense.category.lower() == category.lower():
                filtered_expenses.append(expense)

        return filtered_expenses

    def filter_by_date(self,date):

        filtered_expenses = []

        for expense in self.expenses:
            if expense.date == date:
                filtered_expenses.append(expense)

        return filtered_expenses

    def generate_category_summary(self):

        summary = {}

        for expense in self.expenses:

            category = expense.category

            if category not in summary:
                summary[category] = 0

            summary[category] += expense.amount

        return summary