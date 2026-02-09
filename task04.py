import json

class Budget:
    def __init__(self, json_path=None):
        self._transactions = []

        if json_path is not None:
            with open(json_path, 'r') as file:
                data = json.load(file)

                if "transactions" not in data:
                    raise ValueError
                if not isinstance(data["transactions"], list):
                    raise ValueError

                self._transactions.extend(data["transactions"])                

    def add_transactions(self, amounts):
        self._transactions.extend(amounts)
    
    def print_transactions(self):
        for transaction in self._transactions:
            if transaction == 0:
                continue
            elif transaction > 0:
                print(f"You received {transaction:.2f} euros")
            else:
                print(f"You spent {abs(transaction):.2f} euros")

    def print_sorted_transactions(self):
        for transaction in sorted(self._transactions):
            if transaction == 0:
                continue
            elif transaction > 0:
                print(f"You received {transaction:.2f} euros")
            else:
                print(f"You spent {abs(transaction):.2f} euros")

if __name__ == "__main__":
    myBudget = Budget('transactions.json')
    myBudget.print_transactions()