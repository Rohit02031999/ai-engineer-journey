from datetime import date
from add_expenses import AddExpenses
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
        except Exception as e:
            print(f"{e}")

