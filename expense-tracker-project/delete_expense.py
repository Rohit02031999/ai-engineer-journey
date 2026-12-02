import json
from show_expenses import ShowExpenses
class DeleteExpense:

    def __init__(self, deleteValue):
        self.deleteValue = deleteValue

    def delete_expense(self, deleteValue):
        try:
            with open("expenses.json", "r") as expense_list_file:
                expense_list_data = json.load(expense_list_file)
        except:
            expense_list_data = {}

        if not expense_list_data:
            print("No expense is present yet to delete.")
        else:
            foundExpense = False
            updated_expense_list_data = {"expenses": []}
            for eachExpense in expense_list_data["expenses"]:
                if(eachExpense.get("id") == deleteValue):
                    foundExpense = True
                    continue
                updated_expense_list_data["expenses"].append(eachExpense)

            with open("expenses.json", "w") as updated_expense_list_file:
                json.dump(updated_expense_list_data, updated_expense_list_file, indent=2)
            if not foundExpense:
                print("No record found to delete with the provided ID value")
            else:
                print("Successfully deleted the expense with ID value {}.".format(deleteValue))
                show_expense = ShowExpenses()
                show_expense.show_all_expense()
