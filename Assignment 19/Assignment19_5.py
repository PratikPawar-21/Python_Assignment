from functools import reduce

def check(no):

    count = 0
    for i in range(1,no + 1):
        if no % i == 0:
            count = count + 1

    if count == 2:
        return True
    else:
        return False

product = lambda no1,no2 : no1 if no1 > no2 else no2

add = lambda no : no * 2

def main():
    no = int(input("Enter list:"))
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

    
