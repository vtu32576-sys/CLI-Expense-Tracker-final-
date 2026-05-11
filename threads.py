from threading import Thread

def hi():
    for i in range(10):
        print("hi",i+1)
def hello():
    for i in range(10):
        print("hello",i+1)
if __name__=='__main__':

    t1=Thread(target=hi)           
    t2=Thread(target=hello)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("bye broo")