class BankAccount:

    ROI = 10.5

    def __init__(self,name,balance):

        self.name = name
        self.balance = balance

    def Display(self):

        print("Account holder name :",self.name)
        print("Account balance :",self.balance)

    def Deposit(self, money):

        self.balance = self.balance + money
        print(money, "deposited successfully.")
        print("Updated Balance :", self.balance)

    def Withdraw(self, money):

        if money <= self.balance:
            self.balance = self.balance - money
            print(money, "withdrawn successfully.")
            print("Remaining Balance :", self.balance)
        else:
            print("Insufficient Balance!")

    def CalculateInterest(self):

        Interest = (self.balance * BankAccount.ROI) / 100
        return Interest


def main():

    obj1 = BankAccount("Pratik", 50000)
    obj1.Display()
    obj1.Deposit(10000)
    obj1.Withdraw(15000)

    print("Interest :", obj1.CalculateInterest())

    obj2 = BankAccount("Rahul", 30000)
    obj2.Display()
    obj2.Deposit(50000)
    obj2.Withdraw(40000)

    print("Interest :", obj2.CalculateInterest())


if __name__ == "__main__":
    main()