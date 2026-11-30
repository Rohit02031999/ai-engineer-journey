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
            with open("expenses.json", "r") as expense_file:
                expense_file_data = json.load(expense_file)
        except:
            expense_file_data = {"expenses": []}

        if not expense_file_data:
            expense_file_data = {"expenses": []}
        else:
            expense_file_data["expenses"].append(expense_details)
        
        with open("expenses.json", "w") as expense_file:
            json.dump(expense_file_data, expense_file, indent = 2)
