from functools import reduce

minimum = lambda no1,no2 : no1 if(no1<no2) else no2

def main():
    no = int(input("enter no : "))
   

    list =[]
   

    for i in range (no):
        Num = int(input())
        list.append(Num)
      

    Ret = reduce(minimum,list)

    print("minimum number of given list : ",Ret)

if __name__ == "__main__":
    main()
