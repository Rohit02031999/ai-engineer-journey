import json
import traceback
class FilterCategory:

    def __init__(self, filterValue):
        self.filterValue = filterValue

    def show_filter_value(self, filterValue):
        try:
            with open("expense-tracker-project/expenses.json", "r") as expense_list_file:
                expense_list_data = json.load(expense_list_file)

            for eachExpense in expense_list_data["expenses"]:
                if(eachExpense.get("category") != filterValue):
                    continue
                expenseRowValue = ''
                for eachCategory in eachExpense:
                    if(eachCategory == "category"):
                        continue
                    expenseRowValue+= str(eachExpense[eachCategory]) + ' | '
                print(expenseRowValue[:-2])
        except:
            print("No expenses are recorded yet.")
            traceback.print_exc()