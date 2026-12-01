from datetime import date
from add_expenses import AddExpenses, RecurringExpense
from show_expenses import ShowExpenses
from filter_category import FilterCategory
class MainMenu:

    @staticmethod
    def show_menu():
        try:
            print(
                """====== Expense Tracker ======
                1. Add expense
                2. Add recurring expense
                3. List all expense
                4. Filer by category
                5. Show summary
                6. Delete expense
                7. Exit
                
                Choose an option (1-7):"""
            )

            user_input = int(input())

            if(1 > user_input 
                or user_input > 7):
                raise Exception ("Invalid input. Try again")

            if(user_input == 1):
                expenseAmount = int(input("Amount: "))
                expenseCategory = input("Category: ")
                expenseDesc = input("Description: ")
                expenseDate = date.fromisoformat(input("Date (yyyy-mm-dd): "))

                expense_inst = AddExpenses(expenseAmount, expenseCategory, expenseDesc, expenseDate)
                expense_inst.add_expense(expenseAmount, expenseCategory, expenseDesc, expenseDate)
                expense_inst.__repr__(expenseAmount, expenseCategory, expenseDesc, expenseDate)
                expense_inst.__str__(expenseAmount, expenseCategory, expenseDesc, expenseDate)
            elif(user_input == 2):
                expenseRecrAmount = int(input("Amount: "))
                expenseRecrCategory = input("Category: ")
                expenseRecrDesc = input("Description: ")
                expenseRecrDate = date.fromisoformat(input("Date (yyyy-mm-dd): "))
                expenseRecrOccr = input("Occurrence: ")

                recr_expense_inst = RecurringExpense(expenseRecrAmount, expenseRecrCategory, expenseRecrDesc, expenseRecrDate, expenseRecrOccr)
                recr_expense_inst.add_expense(expenseRecrAmount, expenseRecrCategory, expenseRecrDesc, expenseRecrDate, expenseRecrOccr)
                recr_expense_inst.__repr__(expenseRecrAmount, expenseRecrCategory, expenseRecrDesc, expenseRecrDate, expenseRecrOccr)
                recr_expense_inst.__str__(expenseRecrAmount, expenseRecrCategory, expenseRecrDesc, expenseRecrDate, expenseRecrOccr)
            elif(user_input == 3):
                show_expense = ShowExpenses()
                show_expense.show_all_expense()
            elif(user_input == 4):
                filter_value = input()
                filter_category = FilterCategory(filter_value)
                filter_category.show_filter_value(filter_value)
        except Exception as e:
            print(f"{e}")