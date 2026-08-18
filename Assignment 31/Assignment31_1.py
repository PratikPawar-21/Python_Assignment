import schedule
import time

def display(message):
   print(message)

def main():

    name = input("Enter message :")
    interval = int(input("Enter interval in seconds: "))

    schedule.every(interval).seconds.do(display,name)

    print("Scheduler is running")

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()
