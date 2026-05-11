print("resource opening")
try:
    a=int(input("enter the a"))
    b=int(input("enter the b"))
    result=a/b
    print("result idhigo",result)
except ZeroDivisionError as zde:
    print("an error occured:zero cant be divided",zde)
except ValueError as ve:
    print("numericals only like 1,2,3",ve)  
except Exception:
    print("an unexcepted error occured")      
finally:
    print("resource ends")
print("end of execution")
