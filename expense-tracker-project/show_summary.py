import json
import traceback
class ShowSummary:

    def show_all_expense_summary(self):
        try:
            with open("expense-tracker-project/expenses.json", "r") as expense_list_file:
                expenses_list_data = json.load(expense_list_file)

            total_expense = len(expenses_list_data["expenses"])

            total_expense_value = 0
            highest_expense_value = 0
            highest_expense_details = ''
            lowest_expense_value = expenses_list_data["expenses"][0].get("amount")
            lowest_expense_details = ''

            for each_expense in expenses_list_data["expenses"]:
                total_expense_value+= each_expense.get("amount")

                if(each_expense.get("amount") > highest_expense_value):
                    highest_expense_value = each_expense.get("amount")
                    highest_expense_details = ''
                    if "occurrence" in each_expense:
                        highest_expense_details = str(each_expense.get("amount")) + ' | ' + each_expense.get("category") + ' | ' + each_expense.get("description") + ' | ' + each_expense.get("occurrence")
                    else:
                        highest_expense_details = str(each_expense.get("amount")) + ' | ' + each_expense.get("category") + ' | ' + each_expense.get("description")
                if(each_expense.get("amount") < lowest_expense_value):
                    lowest_expense_value = each_expense.get("amount")
                    lowest_expense_details = ''
                    if "occurrence" in each_expense:
                        lowest_expense_details = str(each_expense.get("amount")) + ' | ' + each_expense.get("category") + ' | ' + each_expense.get("description") + ' | ' + each_expense.get("occurrence")
                    else:
                        lowest_expense_details = str(each_expense.get("amount")) + ' | ' + each_expense.get("category") + ' | ' + each_expense.get("description")
            print(
                """ ====== Expense Summary ======
                Total expenses : {}
                Total expense value : {}
                Highest expense deatils : {}
                Lowest expense deatils : {}
                """
            .format(total_expense, total_expense_value, highest_expense_details, lowest_expense_details))
        except:
            print("No expenses are recorded yet.")
            traceback.print_exc()