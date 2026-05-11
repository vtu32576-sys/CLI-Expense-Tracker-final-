class person:
    def __init__(self,acc_no,acc_pass):
        self.acc_no=acc_no
        self.__acc_pass=acc_pass
    def welcome(self):
        self.__acc_pass(self)
person1=person("123456","abcd")        
print(person1.acc_no)
print(person1.__acc_pass)