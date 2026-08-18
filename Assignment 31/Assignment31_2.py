import schedule
import time

def displaymessage(message):
    print(message)

def main():

    message = input("Enter message:")
    schedule.every(5).seconds.do(displaymessage,message)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()