class BankAccount:
    def __init__(self, account_holder, balance=0.0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ${amount:.2f}. New balance: ${self.balance:.2f}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.balance:
                self.balance -= amount
                print(f"Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}")
            else:
                print("Insufficient funds.")
        else:
            print("Withdrawal amount must be positive.")

    def check_balance(self):
        print(f"Current balance: ${self.balance:.2f}")

def main():

    account = BankAccount("kamaraj",30000)

    while True:
        print("\n----- Banking System ----")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")

        choice=input("Enter the choice :")

        if choice == '1':
            amount=float(input("Enter the to deposit : $"))
            account.deposit(amount)
        elif choice == '2':
            amount=float(input('Enter amount to withdraw : $'))
            account.withdraw(amount)
        elif choice == '3':
            account.check_balance()
        elif choice == "4":
            print("Exiting the Banking System")
            break
        else:
            print("Your'e entered the Invalid Choice")
if __name__ == "__main__":
    main()