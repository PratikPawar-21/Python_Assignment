import time
import multiprocessing
import os

def factorial(data):

    fact = 1

    for i in range(1, data +1):
        fact = fact * i

    return(os.getpid(),data,fact)

def main():
    data = [10,15,20,25]
    Result = []

    start_time = time.perf_counter()

    pobj = multiprocessing.Pool()

    Result = pobj.map(factorial,data)

    pobj.close()
    pobj.join()

    end_time = time.perf_counter()

    for pid , data, fact in Result:
        print(f"Process ID  :{pid}")
        print(f"Input Number  :{data}")
        print(f"factorial is  :{fact}")
        print("-" * 60)

    print(f"\nTime required is {end_time - start_time:.5f}seconds")

if __name__ == "__main__":
    main()
