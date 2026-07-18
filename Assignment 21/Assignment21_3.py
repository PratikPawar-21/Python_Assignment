import threading

def prime(data):

    prime = []

    for no in data:
        if no <= 1:
            continue
        for i in range(2,no):
            if no % i == 0:
                break
        else:
            prime.append(no)

    print(prime)

def nonprime(data):
    non_prime = []

    for no in data:
        if no <= 1:
            non_prime.append(no)
            continue

        for i in range(2,no):
            if no % i == 0:
                non_prime.append(no)
                break

    print(non_prime)

def main():
    no = int(input("size of list"))
    list = []
    print("Enter list elements : ")

    for i in range(no):
        x= int(input())
        list.append(x)

    t1 = threading.Thread(target=prime,args=(list,))
    t2 = threading.Thread(target=nonprime,args=(list,))

    t1.start()
    t1.join()

    t2.start()
    t2.join()

if __name__ == "__main__":
    main()