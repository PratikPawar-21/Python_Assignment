import multiprocessing

def prime(no):
    count_prime = 0

    for i in range(2, no + 1):
        count = 0

        for j in range(1, i + 1):
            if i % j == 0:
                count += 1

        if count == 2:
            count_prime += 1

    return count_prime

def main():
    data = [10000, 20000, 30000, 40000]

    pobj = multiprocessing.Pool()

    result = pobj.map(prime, data)

    pobj.close()
    pobj.join()

    for i in range(len(data)):
        print("Prime numbers between 1 and", data[i], "=", result[i])

if __name__ == "__main__":
    main()