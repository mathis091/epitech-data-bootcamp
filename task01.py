def print_transactions(transactions):
    for transaction in transactions:
        if transaction == 0:
            continue
        elif transaction > 0:
            print(f"You received {transaction:.2f} euros")
        else:
            print(f"You spent {abs(transaction):.2f} euros")

print_transactions([1 , -1, 2, 0, 42.08])