from functools import reduce
check = lambda no : no >=70 and no<=90

product = lambda no1,no2 : no1 * no2

add = lambda no : no + 10

def main():
    no = int(input("enter list:"))
    data = []
    print("Enter elements :")

    for i in range(no):
        num = int(input())

        data.append(num)
    

    fdata = list(filter(check,data))
    print("after filter :",fdata)

    mdata = list(map(add,fdata))
    print("after map :",mdata)

    rdata = reduce(product,mdata)
    print("after reduce :",rdata)

if __name__ == "__main__":
    main()

    
