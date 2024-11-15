import random
def main():
    class User():
        def __init__(self, username, email, age, gender):
            self.username = username
            self.email = email
            self.age = age
            self.gender = gender

        def show_details(self):
            print("Personal Info :")
            print("")
            print("Username : ", self.username)
            print("Email :", self.email)
            print("Age :", self.age)
            print("Gender :", self.gender)

    # Child Class:
    class BankSystem(User):
        def __init__(self, username, email, age, gender):
            super().__init__(username, email, age, gender)
            self.balance = 0
            self.account = username

        def deposit(self,amount):
            self.balance += amount
            print("This Amount Successfully Deposited to your bank balance, Now your Bank balance is $", self.balance)

        def withdraw(self, amount):
            if amount > self.balance:
                print("❌ Insufficient Balance, Your Bank Balance is only $", self.balance, "you can't withdraw", amount,  "at this moment!😥")
            else:
                self.balance -= amount
                print("\n ✅ Withdraw it successfully", amount, "here is your updated bank balance $", self.balance, "😊")

        def view_balance(self):
            print("\n**********")
            self.show_details()
            print("🏛 Your Bank Balance $", self.balance)

        def interest_reward(self,amount):
            interest = amount * 1.05
            self.balance += interest
            print("\nDeposit Complete")
            print("After getting ✨", interest, "interest reward your Bank Balance is now 💲",self.balance)
            self.view_balance()

               


    user = BankSystem('Ilma Salsabil', 'ilma@23mail.com', 23, 'female')
    user.deposit(random.randint(1000, 50000))
    user.withdraw(random.randint(1000, 50000))
    user.interest_reward(random.randint(10, 50))


if __name__ == "__main__":
       main()




