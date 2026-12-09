

class BankAccount:

    def _init__(self, account_holder, account_number, initial_balance = 0):
        if initial_balance < 0:
            raise ValueError("Initial Balance cannot be empty")

        self.account_holder = account_holder
        self.account_number = account_number
        self.__balance = initial_balance
        self.transactions = []


        def deposit(self, amount):
            if amount <= 0:
                raise ValueError("Amount must be positive")


            self.__balance += amount
            self.transactions.append(f"Deposit: {amount}")

        def  withdrawn(self, amount):
            if amount <= 0:
                raise ValueError("Amount must be positive")

            if amount > self.__balance:
                raise ValueError("Insufficient Balance")

            self.__balance -= amount
            self.transactions.append(f"Withdrawn: {amount}")


        def get_balance(self):
            return self.__balance

        def get_transactions(self):
            return self.transactions.copy()

        

        
        