import random
class BankAccount:
    promo_pize=2000
    def __init__(self, name, amt, type, hasPromo=False, isAdmin=False, isFreezed=False):
        if hasPromo:
            amt += self.promo_pize
        self.message_type=type    
        self.account_name=name    
        self.account_balance=amt
        self.account_number=random.randint(100, 900)
        self.admin=isAdmin
        self.freezed=isFreezed

    def deposit(self, amount):
        if amount<=0:
            return "Invalid amount"
        elif self.freezed == False:
            self.account_balance+=amount
            return f"{self.message()}_Credit Alert: {amount} sent successfully, new balance is {self.account_balance}"
            
        else:
            return "Account is frozen"
    
    def withdraw(self, amount):
        if self.freezed == False:
            if amount <= self.account_balance:
                self.account_balance-=amount
                return f"{self.message()}_Debit Alert: {amount} withdrawn successfully, new balance is {self.account_balance}"
                
            else:
                return "Insufficient Balance"
        else: 
            return "Account is frozen"    
        
    def transfer(self, amount, acc):
        if self.freezed == False:
            if amount <= self.account_balance:
                self.withdraw(amount)
                acc.deposit(amount)
                return "Transfer successful"
                        
            else:
                return "Insufficient fund"
        else:
            return "Account is frozen"    
        
    # def transfer(self, amount, acc):
    #     tx=self.withdraw(amount)
    #     if tx == "success":
    #         acc.deposit(amount)
    #         return "Transfer successful"
    #     else:
    #         return tx
        

    def message(self):
        if self.message_type == "sms":
            return "SMS "
        elif self.message_type == "mail":
            return "MAIL "
        elif self.message_type =="sms_mail":
            return "EMAIL & MAIL "
        else:
            return "No message: "


    def freeze(self, acc):
        if acc.account_name == self.account_name:
            return "I can't freeze/unfreeze myself"
        elif self.admin == True:
            if acc.freezed == False:
                acc.freezed = True
                return f"{acc.account_name} Account freezed"
            else:
                return "Account already frozen"
            
        else:
            return "Not an admin"    



    def unfreeze(self, acc):
        if acc.account_name == self.account_name:
            return "I can't unfreeze/freeze myself"
        if self.admin == True:
            if acc.freezed == True:
                acc.freezed = False
                return f"{acc.account_name} Account unfreezed"
            else:
                return "Account isn't frozen"
            
        else:
            return "Not an admin"                    


tom=BankAccount("Tom", 1000, "mail", True)
joy=BankAccount("Joy", 2000, "sms")
ella=BankAccount("Ella", 2000, "sms_mail")
steve=BankAccount("Steve", 2000, "sms", True, True)

print(steve.freeze(tom))
print(tom.deposit(2000))
print(steve.unfreeze(tom))
print(tom.deposit(2000))





# print(joy.deposit(2000))
# print(ella.deposit(1000))

# print(tom.withdraw(2000))
#print(joy.withdraw(2000))
# print(ella.withdraw(1000))

#print(tom.account_number)
#print(joy.account_number)

# print(tom.account_balance)
# print(joy.account_balance)

#print(tom.withdraw(2000))
#print(joy.withdraw(100000))

#print(tom.transfer(2000, joy))
# print(tom.account_balance)

# print(joy.account_balance)
#print(joy.deposit(2000))
        