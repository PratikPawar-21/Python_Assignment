import schedule
import time
import datetime

def weaklygoals():
    print("start your weakly goal:")

def weaklyprogress():
    print("Review your weakly progress :")

def workcompleted():
    print("weakly work completed :")


def main():

    schedule.every().monday.at("09:00").do(weaklygoals)
    schedule.every().wednesday.at("17:00").do(weaklyprogress)
    schedule.every().friday.at("18:00").do(workcompleted)

    print("weakly schedular start :")

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()

