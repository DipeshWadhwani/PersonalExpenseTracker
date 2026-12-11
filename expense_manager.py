from expense import Expense

class ExpenseManager:
    def __init__(self):
        self.expenses = [] # stores all expense objects
        self.next_id = 1   # keeps track of the next available id

    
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
            expense.ttile = title

        if amount is not None:
            expense.amount=amount

        if category is not None:
            expense.category = category

        if date is not None:
            expense.date = date

        if description is not None:
            expense.description = description

        return expense
    