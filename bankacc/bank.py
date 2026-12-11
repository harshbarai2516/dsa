from account import BankAccount


class Bank:

    def __init__(self):
        self.accounts = {}

        self.next_account_no = 1001


        def create_account(self, name, initial_deposit = 0):

            account_number = str(self.next_account_no)

            account = BankAccount(
                name, account_number, initial_deposit
            )

            self.account[account_number] = account

            self.next_account_no += 1

            return account

        def find_Account(self, account_number):
            return self.accounts.get(str(account_number))

        def display_accounts(self):
            for account in self.accounts.value():
                print(
                    account.account_holder,
                    account.account_number,
                    account.get_balance
                )
