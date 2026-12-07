#Bank Transaction

class BankAccount:
    def __init__(self, accountNum, initialBalance):
        #Set the encapsulated attributes upon object initialisation
        self.__accountNum = accountNum
        self.__initialBalance = initialBalance

    #Getters
    def getAccountNum(self):
        return self.__accountNum

    def getBalance(self):
        return self.__initialBalance

    #Setters
    def setAccountNum(self, accountNum):
        self.__accountNum = accountNum

    def setBalance(self, initialBalance):
        self.__initialBalance =  initialBalance

class Deposit(BankAccount):
    #Constructors
    def __init__(self, accountNum, initialBalance, deposit):
        super().__init__(accountNum, initialBalance)
        self.deposit = deposit

    #Check if there is a positive deposit amount and add it to the account
    def myDeposit(self, amount):
        if amount > 0:
            self.setBalance(self.getBalance() + amount)
        else:
            print("Deposit must be more than £0.")

class Withdraw(Deposit):

    #Constructor
    def __init__(self, accountNum, initialBalance, amount):
        super().__init__(accountNum, initialBalance, 0)
        self.amount = amount

    def myWithdraw(self, amount):
        #First check for if there's enough money to withdraw and move it out
        if amount <= self.getBalance():
            self.setBalance(self.getBalance() - amount)
            print(f"Current balance after transaction: £{self.getBalance():.2f}")
            return

        #
        if amount > self.getBalance():
            print("Withdraw amount more than balance.")

            answer = input("Do you need an overdraft? Enter (Y/N): ").strip().lower()
            if answer == "y":
                print(f"Current balance after transaction: £{self.getBalance() - amount}")
                
                while True:
                    #Interest rate range validation
                    try:
                        interest = float(input("Enter interest rate: "))
                        if interest < 0 or interest > 100:
                            raise ValueError(f"Enter a valid interest rate.")
                        break
                    except ValueError as error:
                        if "invalid literal" in str(error):
                            print("Enter an integer")
                        else: 
                            print(error)

                print(f"Current balance after {interest}% overdraft charges: £{(self.getBalance() - amount)*(interest/100)}")
                hold = self.getBalance()
                hold = hold - amount
                total = hold
                hold = hold *(interest/100)*-1
                total = total - hold
                print(f"Monthly overdraft charges plus interest: £{total:.2f}")
            else:
                print("Thank you for banking with us! See you again!! ")

class Transaction(Withdraw):
    def __init__(self, accountNum, initialBalance, withdraw):
        super().__init__(accountNum, initialBalance, withdraw)
        self.withdraw = withdraw

class BankAccountTest:
    def run(self):

        while True:
            #input negative value input validation + preventing type errors
            try:
                accountNumber = int(input("Enter account number: "))
                balance = float(input("Enter account balance: "))
                deposit = float(input("Enter deposit: "))
                withdraw = float(input("Enter amount to withdraw: "))
                if accountNumber < 0:
                    raise ValueError(f"Please enter a valid account number")
                if balance < 0:
                    raise ValueError(f"Please enter a positive balance")
                if deposit < 0: 
                    raise ValueError(f"Please enter a positive deposit")
                if withdraw < 0: 
                    raise ValueError(f"Please enter a positive withdrawl")
                break
            except ValueError as error:
                if "invalid literal" in str(error):
                    print("Enter an integer/float")
                else: 
                    print(error)

        #Create objects, bank account
        account = BankAccount(accountNumber, balance)
        print(f"Customer with account number: {account.getAccountNum()} has an initial bank account balance of: £{account.getBalance():.2f}")

        #Ask for deposit
        depositAccount = Deposit(accountNumber, balance, deposit)
        depositAccount.myDeposit(deposit)
        print(f"Total balance after deposit: £{depositAccount.getBalance():.2f}")

        #Run withdrawls
        transaction = Transaction(accountNumber, depositAccount.getBalance(), withdraw)
        transaction.myWithdraw(withdraw)

test = BankAccountTest()
test.run()





                      

                




