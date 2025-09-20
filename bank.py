
class Bank:
    name = "HDFC Bank"
    def __init__(self, acc_num, name, acc_type, bal = 5000):
        self.acc_number = acc_num
        self.name = name
        self.acc_type = acc_type
        self.balance = bal

    def show_details(self): 
        print(f"""Account Number: {self.acc_number}
Account Holder Name: {self.name}
Account Type: {self.acc_type}
Account Balance: {self.balance}
""")  
    def show_balance(self):
        print("Your avaiable balance is: {self.balance}")
     

    def deposite(self):
       pass

    def withdraw(self):
       pass

bank_obj = Bank(1123456, "Ram", "Saving", 125000)
bank_obj.show_details()

         
