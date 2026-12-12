class Budget:
    def __init__(self):
        self._transactions = []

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
    myBudget = Budget()
    myBudget.add_transactions([512,42.08, -12, 0])
    myBudget.add_transactions([-9000, 0, 2])

    myBudget.print_transactions()
    print('---')
    myBudget.print_sorted_transactions()