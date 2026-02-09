def print_sorted_transactions(transactions):
    for transaction in sorted(transactions):
        if transaction == 0:
            continue
        elif transaction > 0:
            print(f"You received {transaction:.2f} euros")
        else:
            print(f"You spent {abs(transaction):.2f} euros")

if __name__ == "__main__":
    print_sorted_transactions([512 , 34 , -123 , 0, 42.08 , -1])