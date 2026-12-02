import json
class ShowExpenses:

    def show_all_expense(self):
        try:
            with open("expenses.json", "r") as expense_list_file:
                expense_list_data = json.load(expense_list_file)
        except:
            expense_list_data = {}

        if not expense_list_data:
            print("No expenses are recorded yet.")
        else:
            for eachExpense in expense_list_data["expenses"]:
                expenseRowValue = str(eachExpense.get("id")) + ' | '
                for eachCategory in eachExpense:
                    if(eachCategory == "id"):
                        continue
                    expenseRowValue+= str(eachExpense[eachCategory]) + ' | '
                print(expenseRowValue[:-2])

