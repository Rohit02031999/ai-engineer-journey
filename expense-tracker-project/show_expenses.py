import json
import traceback
class ShowExpenses:

    def show_all_expense(self):
        try:
            with open("expense-tracker-project/expenses.json", "r") as expense_list_file:
                expense_list_data = json.load(expense_list_file)

            for eachExpense in expense_list_data["expenses"]:
                expenseRowValue = str(eachExpense.get("id")) + ' | '
                for eachCategory in eachExpense:
                    if(eachCategory == "id"):
                        continue
                    expenseRowValue+= str(eachExpense[eachCategory]) + ' | '
                print(expenseRowValue[:-2])
        except:
            print("No expenses are recorded yet.")
            traceback.print_exc()