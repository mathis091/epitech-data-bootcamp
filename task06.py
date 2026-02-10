import json

class Budget:
    def __init__(self, json_path=None):
        self._transactions = {}

        if json_path is not None:
            with open(json_path, 'r') as file:
                data = json.load(file)

                if "transactions" not in data:
                    raise ValueError
                if not isinstance(data["transactions"], list):
                    raise ValueError
                
                for entry in data["transactions"]:
                    category = entry["category"]
                    values = entry["values"]
                    # print(category)
                    # print(values)

                    filtered_values = [value for value in values if value != 0]
                    # print(filtered_values)

                    if category not in self._transactions:
                        self._transactions[category] = []
                    self._transactions[category].extend(filtered_values)

                # print(self._transactions)                

    def add_transactions(self, values, category):
        filtered_values = [value for value in values if value != 0]
        if category not in self._transactions:
            self._transactions[category] = []
        self._transactions[category].extend(filtered_values)
    
    def print_transactions(self, category=None):
        if category is not None:
            transactions = self._transactions.get(category)
            for transaction in transactions:
                if transaction == 0:
                    continue
                elif transaction > 0:
                    print(f"You received {transaction:.2f} euros")
                else:
                    print(f"You spent {abs(transaction):.2f} euros")
        else:
            categories = sorted(self._transactions.keys())
            first_printed = True

            for category in categories:
                if len(self._transactions[category]) == 0:
                    continue
                else:
                    if not first_printed:
                        print()
                    first_printed = False

                    print(f"[{category}]")
                    for transaction in self._transactions[category]:
                        if transaction == 0:
                            continue
                        elif transaction > 0:
                            print(f"You received {transaction:.2f} euros")
                        else:
                            print(f"You spent {abs(transaction):.2f} euros")

    def print_sorted_transactions(self, category=None):
        if category is not None:
            transactions = self._transactions.get(category)
            for transaction in sorted(transactions):
                if transaction == 0:
                    continue
                elif transaction > 0:
                    print(f"You received {transaction:.2f} euros")
                else:
                    print(f"You spent {abs(transaction):.2f} euros")
        else:
            categories = sorted(self._transactions.keys())
            first_printed = True

            for category in categories:
                if len(self._transactions[category]) == 0:
                    continue
                else:
                    if not first_printed:
                        print()
                    first_printed = False

                    print(f"[{category}]")
                    for transaction in self._transactions[category]:
                        if transaction == 0:
                            continue
                        elif transaction > 0:
                            print(f"You received {transaction:.2f} euros")
                        else:
                            print(f"You spent {abs(transaction):.2f} euros")
        
    def get_categories(self):
        return sorted(self._transactions)
    
    def get_balance(self):
        balance = 0
        for category in self._transactions:
            balance += sum(self._transactions[category])
        return f"{balance:.2f}"
    
    def save_transactions(self, json_path):
        categories = self.get_categories()
        filtered_categories = [category for category in categories if len(self._transactions[category]) > 0]
        
        data = {"transactions": []}
        for category in filtered_categories:
            data["transactions"].append({"category": category, "values": self._transactions[category]})
        
        with open(json_path, 'w') as file:
            json.dump(data, file, indent=4)
        

if __name__ == "__main__":
    myBudget = Budget('transactions.json')
    # myBudget.print_transactions(category="transportation")
    # myBudget.print_transactions()
    # print(myBudget.get_categories())
    # for category in myBudget.get_categories():
    #     myBudget.print_sorted_transactions(category)
    # print('---')
    # myBudget.print_transactions()

    myBudget.add_transactions([230,12.5,-60], "new_category")
    myBudget.print_transactions()

    myBudget.save_transactions('test.json')
    print(f"Balance: {myBudget.get_balance()} euros")
