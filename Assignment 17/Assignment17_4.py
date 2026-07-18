def factors(no):

    sum = 0

    for i in range(1,no):
        if no % i == 0:
            sum = sum + i
    
    return sum

     
def main():

   

    no = int(input("Enter a Number :"))

    ret = factors(no)

    print(ret)

    


if __name__ == "__main__":
    main()