import schedule
import time
import datetime

def WriteTime():
    fobj = open("Marvellous.txt", "a")

    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    fobj.write("Task executed at: " + current_time + "\n")

    fobj.close()

    print("Task executed at:", current_time)

def main():
    
    schedule.every(5).minutes.do(WriteTime)

    print("Scheduler started... Press Ctrl + C to stop.")

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()
