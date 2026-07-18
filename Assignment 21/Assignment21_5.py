import threading

def add(data):
    Sum = 0

    for i in data:
        Sum = Sum + i

    print("Sum is : ",Sum)
    

def product(data):
    Product = 1

    for i in data:
        Product = Product * i

    print("Product is : ",Product)
 

def main():

    no = int(input("enter size of list :"))
    data = []
    print("Enter list elemensts : ")
    for i in range(no):
        x = int(input())
        data.append(x)

    t1 = threading.Thread(target=add,args=(data,))
    t2 = threading.Thread(target=product,args=(data,))

    t1.start()
    t1.join()
    t2.start()
    t2.join()


if __name__ == "__main__":
    main()