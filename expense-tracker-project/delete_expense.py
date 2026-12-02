import json
from show_expenses import ShowExpenses
import traceback
class DeleteExpense:

    def __init__(self, deleteValue):
        self.deleteValue = deleteValue

    def delete_expense(self, deleteValue):
        try:
            with open("expense-tracker-project/expenses.json", "r") as expense_list_file:
                expense_list_data = json.load(expense_list_file)

            foundExpense = False
            updated_expense_list_data = {"expenses": []}
            for eachExpense in expense_list_data["expenses"]:
                if(eachExpense.get("id") == deleteValue):
                    foundExpense = True
                    continue
                updated_expense_list_data["expenses"].append(eachExpense)

            with open("expense-tracker-project/expenses.json", "w") as updated_expense_list_file:
                json.dump(updated_expense_list_data, updated_expense_list_file, indent=2)
            if not foundExpense:
                print("No record found to delete with the provided ID value")
            else:
                print("Successfully deleted the expense with ID value {}.".format(deleteValue))
                show_expense = ShowExpenses()
                show_expense.show_all_expense()
        except:
            print("No expense is present yet to delete.")
            traceback.print_exc()