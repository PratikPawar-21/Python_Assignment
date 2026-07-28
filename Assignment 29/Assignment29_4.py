

def main():
    try:

        file1 = input("Enter first file :")
        file2 = input("Enter second file :")


        fobj1 = open(file1, "r")
        fobj2 = open(file2, "r")
        line1 = []
        line2 = []
        
        for l1 in fobj1:
            line1.append(l1)
        
        for l2 in fobj2:
            line2.append(l2)

        if line1 == line2:
             print("Success")   
        else:
            print("Fail")
        

        fobj1.close()
        fobj2.close()

    except FileNotFoundError:
        print("File not found")

if __name__ == "__main__":
    main()

"""if file1 == file2:
            print(success)
        else:
            print(failure)
"""
