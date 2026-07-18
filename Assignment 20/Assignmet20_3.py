import threading

def evenlist(data):
    sum = 0
    for i in data:
        if i % 2 == 0:
            print(i)
            sum = sum + i
    print("Sum of Even Elements =", sum)

def oddlist(data):
    sum = 0
    for i in data:
        if i % 2 != 0:
            print(i)
            sum = sum + i
    print("Sum of Odd Elements =", sum)

def main():
    data = []

    n = int(input("Enter number of elements: "))

    print("Enter list elements:")
    for i in range(n):
        data.append(int(input()))

    t1 = threading.Thread(target=evenlist, args=(data,))
    t2 = threading.Thread(target=oddlist, args=(data,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Exit from main")

if __name__ == "__main__":
    main()