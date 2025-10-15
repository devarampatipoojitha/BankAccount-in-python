class BlankAccount
    def __init__(self,owner,balance):
        self.owner = owner       # public
        self._balance = balance  # private

    def bygetter(self):
            return self.__balance
        
        def bysetter(self. amount):
            if amount >=():
                self.__balance = amount
            else:
                print("Invalid amount")

obj = BankAccount("Imran". 2200)

print(obj.bygetter())

obj.bysetter(54000)   #Safe update
print(obj.bygetter()) #Output:54000

#Direct access
#print(obj._balance) #AttributeError
                     
