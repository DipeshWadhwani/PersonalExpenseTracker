from expense_manager import ExpenseManager

manager = ExpenseManager()

expense = manager.add_expense(

    title="Lunch",
    amount=250,
    category="Food",
    date="2026-12-14",
    description = "Lunch at restaurant"
)

print(expense.title)
print(expense.amount)
print(expense.expense_id)

print(manager.expenses)

# test 1 - adding passed!

# 2. verifying ID increments

expense2 = manager.add_expense(
    title="Bus Ticket",
    amount=50,
    category="Travel",
    date="2026-12-14",
    description="Travel to college"
)

print(expense2.expense_id)
print(manager.next_id)

# test 2 - passed 

# test 3 - Test invalid amount

# expense3 = manager.add_expense(
#     title="Inavlid expense",
#     amount=-100,
#     category="Food",
#     date="2026-12-12",
#     description="Testing invalid amount"
# )

# Test 3 passed

# test view_expenses

all_expenses = manager.view_expenses()

print(all_expenses)
print(len(all_expenses))
print(all_expenses[0].title)
print(all_expenses[1].title)

# test 4 passed 

# test 5 - get expense

found_expense = manager.get_expense(1)

print(found_expense.title)
print(found_expense.amount)
print(found_expense.expense_id)

# test passed 

# Test 6 — Search for a non-existing expense

not_found = manager.get_expense(5)
print(not_found)

# test passed 

# test 7- update expense

updated_expense = manager.update_expense(
    expense_id=1,
    amount=350
)

print(updated_expense.title)
print(updated_expense.amount)
print(updated_expense.category)
print(updated_expense.expense_id)

# test passed 
