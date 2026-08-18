import schedule
import time
import datetime

def DisplayDateTime():
    now = datetime.now()
    print("Current Date and Time:", now.strftime("%d-%m-%Y %I:%M:%S %p"))

def main():
    schedule.every(1).minutes.do(DisplayDateTime)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()