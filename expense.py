class Expense:
    def __init__(self,title,amount,category,date,description,expense_id=None):
        self.expense_id=expense_id
        self.title=title
        self.amount=amount
        self.category=category
        self.date=date
        self.description=description

    