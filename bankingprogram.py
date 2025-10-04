class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: {amount}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.balance:
                self.balance -= amount
                print(f"Withdrew: {amount}")
            else:
                print("Insufficient funds.")
        else:
            print("Withdrawal amount must be positive.")

    def display_balance(self):
        print(f"{self.owner}'s Balance: {self.balance}")

def main():
    name = input("Enter account owner's name: ")
    account = BankAccount(name)

    while True:
        print("\n1. Deposit\n2. Withdraw\n3. Display Balance\n4. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            amount = float(input("Enter deposit amount: "))
            account.deposit(amount)
        elif choice == '2':
            amount = float(input("Enter withdrawal amount: "))
            account.withdraw(amount)
        elif choice == '3':
            account.display_balance()
        elif choice == '4':
            print("Terima kasih sudah menggunakan layanan kami! Sampai jumpa!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()