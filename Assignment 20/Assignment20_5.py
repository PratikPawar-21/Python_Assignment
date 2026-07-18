import threading

def number():
    print("number from 1 to 50:")
    for i in range(1, 51 + 1):
        print(i,end=" ")
    print()

def reverce():
    print("reverce number:")
    for i in range(50, 0, -1):
        print(i,end=" ")

def main():
    t1 = threading.Thread(target=number)
    t2 = threading.Thread(target=reverce)

    t1.start()
    t2.start()

    t1.join()          
    t2.join()         

    print("Exit from main")

if __name__ == "__main__":
    main()