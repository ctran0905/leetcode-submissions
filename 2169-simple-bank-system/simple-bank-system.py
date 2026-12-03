class Bank:

    def __init__(self, balance: list[int]):
        self.account_balances = {} # account (int) -> balance (int)
        self.n = len(balance)

        for i in range(self.n):
            self.account_balances[i+1] = balance[i]

    def transfer(self, account1: int, account2: int, money: int) -> bool:
        # given account1 & account2, want to change balance of both accounts

        # check if valid transaction
        valid_accounts = (1 <= account1 <= self.n) and (1 <= account2 <= self.n)
        # valid_amount = (money <= self.account_balances[account1])

        if valid_accounts and (money <= self.account_balances[account1]): # valid transaction
            # execute transaction
            self.withdraw(account1, money)
            self.deposit(account2, money)
            return True

        return False 

    def deposit(self, account: int, money: int) -> bool:
        # given account, want to change balance
        
        # check if valid transaction
        valid_account = (1 <= account <= self.n) # account is between 1 & n

        # if valid transaction
        if valid_account:
                # update balance 
                self.account_balances[account] += money
                return True
        
        return False

    def withdraw(self, account: int, money: int) -> bool:
        # given account, want to change balance
        
        # check if valid transaction
        # valid_account = (1 <= account <= self.n) # account is between 1 & n
        # valid_amount = (money <= self.account_balances[account]) # money is <= account balance
        
        # if valid transaction
        if (1 <= account <= self.n) and (money <= self.account_balances[account]):
            self.account_balances[account] -= money
            return True
        
        return False

# Your Bank object will be instantiated and called as such:
# obj = Bank(balance)
# param_1 = obj.transfer(account1,account2,money)
# param_2 = obj.deposit(account,money)
# param_3 = obj.withdraw(account,money)