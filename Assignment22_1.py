import multiprocessing

def square(no):
    sum = 0
    for i in range(1,no +1):
        s = i * i
        print(s)
    sum = sum + s
    print("sum of square",sum)

def main():
    data = [10000,20000,30000,40000]
    res = []

    sobj = multiprocessing.Pool()
    res = sobj.map(square,data)

    sobj.Close()
    sobj.join()

    print("result is ",res)

if __name__ == "__main__":
    main()