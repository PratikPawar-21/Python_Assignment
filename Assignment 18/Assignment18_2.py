from functools import reduce

maximum = lambda no1,no2 : no1 if(no1>no2) else no2

def main():
    no = int (input("Enter a Number :"))

    list=[]

    for i in range(no):
        num = int(input())
        list.append(num)

    Ret = reduce(maximum,list)

    print("maximun number from list:",Ret)

if __name__ == "__main__":
    main()
