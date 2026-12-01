import json
class FilterCategory:

    def __init__(self, filterValue):
        self.filterValue = filterValue

    def show_filter_value(self, filterValue):
        try:
            with open("expenses.json", "r") as expense_list_file:
                expense_list_data = json.load(expense_list_file)
        except:
            expense_list_data = {}

        if not expense_list_data:
            print("No expenses are recorded yet.")
        else:
            for eachExpense in expense_list_data["expenses"]:
                if(eachExpense.get("category") != filterValue):
                    continue
                expenseRowValue = ''
                for eachCategory in eachExpense:
                    if(eachCategory == "category"):
                        continue
                    expenseRowValue+= str(eachExpense[eachCategory]) + ' | '
                print(expenseRowValue[:-2])