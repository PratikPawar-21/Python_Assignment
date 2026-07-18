from functools import reduce
import threading

Maximum = lambda no1,no2 : no1 if no1 > no2 else no2
Minimum = lambda no1,no2 : no1 if no1 < no2 else no2

def maximumx(data):
    ret = reduce(Maximum,data)
    print("Maximum number:",ret)

def minimumx(data):
    ret = reduce(Minimum,data)
    print("Minimum number:",ret)

def main():

    no = int(input("size of list"))
    data = []
    for i in range(no):
        x = int(input())
        data.append(x)
    t1 = threading.Thread(target=maximumx,args=(data,))
    t2 = threading.Thread(target=minimumx,args=(data,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()



if __name__ =="__main__":
    main()