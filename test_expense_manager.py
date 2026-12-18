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

# test 8 - Update a non existing expense

result = manager.update_expense(
    expense_id = 100,
    amount=500
)
print(result)

# passed 

# test 9 - Update with an invalid  amount

# manager.update_expense(
#     expense_id=1,
#     amount=-500
# )

# passed

# test 10 - delete expense

# result = manager.delete_expense(2)
# print(result)
# print(manager.view_expenses())

# test 11 - Delete a non existing expense

# result = manager.delete_expense(100)

# print(result)
# print(manager.view_expenses())


# test 12 - calculate_expenditure()

manager = ExpenseManager()

manager.add_expense("Lunch", 350, "Food", "2026-12-14", "Lunch")
manager.add_expense("Bus Ticket", 50, "Travel", "2026-12-14", "Bus")
manager.add_expense("Movie", 200, "Entertainment", "2026-12-15", "Movie ticket")

total = manager.calculate_expenditure()

print(total)

# passed 

# test 13 - calculate expenditure when there are no expenses 

empty_manager = ExpenseManager()

total = empty_manager.calculate_expenditure()

print(total)

# passed 

# test 14 - filter by category

manager = ExpenseManager()

manager.add_expense("Lunch", 350, "Food", "2026-12-14", "Lunch")
manager.add_expense("Bus Ticket", 50, "Travel", "2026-12-14", "Bus")
manager.add_expense("Dinner", 250, "Food", "2026-12-15", "Dinner")
manager.add_expense("Movie", 200, "Entertainment", "2026-12-15", "Movie")

food_expenses = manager.filter_by_category("Food")

for expense in food_expenses:
    print(expense.title, expense.amount)

# passed 

# test 15 - category filtering with different letter cases

food_expenses = manager.filter_by_category("fOoD")

for expense in food_expenses:
    print(expense.title)

# passed 

# test 16 - filter by date 


date_expenses = manager.filter_by_date("2026-12-14")

for expense in date_expenses:
    print(expense.title, expense.date)

# test 17 - generate category summary 

summary = manager.generate_category_summary()

print(summary)

# test passed 

# test 18 - empty category summary 

empty_manager = ExpenseManager()

summary = empty_manager.generate_category_summary()

print(summary)

# passed 

# test 19 - testing Expense.py

from expense import Expense

test_expense = Expense(
    title="Lunch",
    amount=350,
    category="Food",
    date="2026-12-14",
    description="Lunch at restaurant",
    expense_id=1
)

print(test_expense.title)
print(test_expense.amount)
print(test_expense.category)
print(test_expense.date)
print(test_expense.description)
print(test_expense.expense_id)

# passed 

# test 20 - default value of expense_id

test_expense = Expense(
    title="Coffee",
    amount=120,
    category="Food",
    date="2026-12-18",
    description="Evening coffee"
)

print(test_expense.expense_id)

# test 21 - valid IDs dont get reused after deletion

manager = ExpenseManager()

manager.add_expense("Lunch", 350, "Food", "2026-12-18", "Lunch")
manager.add_expense("Coffee", 120, "Food", "2026-12-18", "Coffee")

manager.delete_expense(1)

new_expense = manager.add_expense(
    "Dinner", 250, "Food", "2026-12-18", "Dinner"
)

print(new_expense.expense_id)
print(manager.next_id)

# passed 

# test 22 - verify deleting an expense doesnt affect other expenses 

manager = ExpenseManager()

manager.add_expense("Lunch", 350, "Food", "2026-12-18", "Lunch")
manager.add_expense("Coffee", 120, "Food", "2026-12-18", "Coffee")
manager.add_expense("Dinner", 250, "Food", "2026-12-18", "Dinner")

manager.delete_expense(2)

for expense in manager.view_expenses():
    print(expense.expense_id, expense.title)

# passed 

# test 23 - verify partial updates 

manager = ExpenseManager()

manager.add_expense(
    "Lunch", 350, "Food", "2026-12-18", "Lunch"
)

updated = manager.update_expense(1, amount=500)

print(updated.title)
print(updated.amount)
print(updated.category)
print(updated.date)
print(updated.description)

# passed 

# test 24 - update multiple fields simultaneously 

manager = ExpenseManager()

manager.add_expense(
    "Lunch", 350, "Food", "2026-12-18", "Lunch"
)

updated = manager.update_expense(
    1,
    title="Dinner",
    amount=600,
    category="Food & Dining"
)

print(updated.title)
print(updated.amount)
print(updated.category)

# passed 

# Test 25 — Invalid amount during add_expense()

# manager = ExpenseManager()

# manager.add_expense(
#     "Coffee",
#     0,
#     "Food",
#     "2026-12-18",
#     "Coffee"
# )

# Test 26 — Calculate expenditure after deleting an expense

manager = ExpenseManager()

manager.add_expense("Lunch", 350, "Food", "2026-12-18", "Lunch")
manager.add_expense("Coffee", 120, "Food", "2026-12-18", "Coffee")
manager.add_expense("Dinner", 250, "Food", "2026-12-18", "Dinner")

print(manager.calculate_expenditure())

manager.delete_expense(2)

print(manager.calculate_expenditure())

# Test 27 — Verify the manager handles an empty expense list

manager = ExpenseManager()

manager.add_expense("Coffee", 120, "Food", "2026-12-18", "Coffee")

manager.delete_expense(1)

print(manager.view_expenses())
print(manager.calculate_expenditure())
print(manager.generate_category_summary())