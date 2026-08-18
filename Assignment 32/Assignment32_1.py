import schedule
import time
import datetime

def newfilecreation():

    currenttime = datetime.datetime.now().strftime("%d_%m_%Y_%H_%M_%S")
    FileName = f"File_{CurrentTime}.txt"

    fobj = open(file,"w")
    fobj.write(f"File Name : {FileName}\n")
    fobj.write(f"Creation date : {datetime.date.today()}\n")
    fobj.write(f"Creation time : {datetime.datetime.now().strftime('%H:%M:%S')}\n")

    fobj.close()

    print(f"file successfully created :",{FileName})

def main():
    schedule.run_pending()
    time.sleep(1)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()
