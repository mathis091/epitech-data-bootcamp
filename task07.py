from task06 import Budget
import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("json_path")
    args = parser.parse_args()

    try:
        myBudget = Budget(args.json_path)
    except (FileNotFoundError):
        print("no crash man cool\n")
        myBudget = Budget()

    while True:
        print("Choose between:\n1 - consult my balance\n2 - add new transaction\n3 - consult your transactions history\n4 - quit")
        choice = input("> ")

        if choice == "1":
            print(f"Balance: {myBudget.get_balance()} euros")
        elif choice == "2":
            category = input("Category: ")
            if len(category) == 0:
                print("Invalid category")
                continue

            value = input("Value: ")
            if not value.isdigit():
                print("Invalid value")
                continue
            
            myBudget.add_transactions([float(value)], category)
            print("Transaction added")
    
        elif choice == "3":
            if all(len(values)== 0 for values in myBudget._transactions.values()):
                print("No transactions to display")
            else:
                myBudget.print_transactions()
        elif choice == "4":
            myBudget.save_transactions(args.json_path)
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
