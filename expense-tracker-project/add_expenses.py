import json
class AddExpenses:

    def __init__(self, amount, category, description, date):
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date

    def add_expense(self, amount, category, description, date):
        expense_details = {}
        expense_details["amount"] = amount
        expense_details["category"] = category
        expense_details["description"] = description
        expense_details["date"] = date.isoformat()
        self.dump_json(expense_details)

    def dump_json(self, expense_details):
        try:
            with open("expense-tracker-project/expenses.json", "r") as expense_file:
                expense_file_data = json.load(expense_file)
        except:
            expense_file_data = {"expenses": []}

        if not expense_details:
            expense_file_data = {"expenses": []}
        else:
            existingExpenseCount = len(expense_file_data["expenses"])
            expense_details["id"] = existingExpenseCount+1
            expense_file_data["expenses"].append(expense_details)
        
            with open("expense-tracker-project/expenses.json", "w") as expense_file:
                json.dump(expense_file_data, expense_file, indent = 2)
            self.__str__(expense_details["id"])

    def __str__(self, expense_id):
        print("Expense has been added successfully with Id number - {}".format(expense_id))


class RecurringExpense (AddExpenses):

    def __init__(self, amount, category, description, date, occurrence):
        super().__init__(amount, category, description, date)
        self.occurrence = occurrence

    def add_expense(self, amount, category, description, date, occurrence):
        expense_details = {}
        expense_details["amount"] = amount
        expense_details["category"] = category
        expense_details["description"] = description
        expense_details["date"] = date.isoformat()
        expense_details["occurrence"] = occurrence
        super().dump_json(expense_details) 
