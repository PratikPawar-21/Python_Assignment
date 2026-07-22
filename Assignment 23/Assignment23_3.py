import time
import multiprocessing
import os

def Evennumber(data):

    Ret = 0

    for i in range(1, data +1):
        if i % 2 == 0:
            Ret = Ret + 1

    return(os.getpid(),data,Ret)

def main():
    data = [100000,200000,300000,400000]
    Result = []

    start_time = time.perf_counter()

    pobj = multiprocessing.Pool()

    Result = pobj.map(Evennumber,data)

    pobj.close()
    pobj.join()

    end_time = time.perf_counter()

    for pid , data, Ret in Result:
        print(f"Process ID  :{pid}")
        print(f"Input Number  :{data}")
        print(f"even number is  :{Ret}")
        print("-" * 60)

    print(f"\nTime required is {end_time - start_time:.5f}seconds")

if __name__ == "__main__":
    main()
