class Transaction:
    def __init__(self, amount, category, date):
        self.__amount = amount  # Private variable (Encapsulation)
        self.category = category
        self.date = date

    # Getter: To see the amount
    @property
    def amount(self):
        return self.__amount

    # Setter: To change the amount with safety checks
    @amount.setter
    def amount(self, value):
        if value < 0:
            print("Error: Amount cannot be negative!")
        else:
            self.__amount = value

# Execution
try:
    p1 = Transaction(int(input("enter the amount")),(str(input("enter the category"))),(str(input("enter the date"))))
    print("Amount is :",p1.amount)
    print("category is :",p1.category)
    print("date is :",p1.date)
except ZeroDivisionError as zde:
    print("an error occured:zero cant be divided",zde)
except ValueError as ve:
    print("numericals only like 1,2,3",ve)  
except Exception:
    print("an unexcepted error occured")      


print("end of recording")