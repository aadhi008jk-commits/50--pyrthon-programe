# P09 - ATM withdrawal validator
def main():
    try:
        balance = float(input("Account balance: "))
        amount = float(input("Withdrawal amount: "))
        minimum_note = float(input("Minimum withdrawal denomination (assumption, e.g. 100): "))
        if balance < 0 or amount <= 0 or minimum_note <= 0:
            raise ValueError("Balance must be non-negative; amount and denomination must be positive.")
        if amount > balance:
            print("Transaction declined: insufficient balance.")
        elif amount % minimum_note != 0:
            print(f"Transaction declined: amount must be a multiple of {minimum_note:g}.")
        else:
            print(f"Withdrawal approved. Remaining balance: {balance - amount:.2f}")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
