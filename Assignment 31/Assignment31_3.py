import schedule
import time
import datetime
import os

def Directoryscaner(Directorypath):

    Fcount = 0
    Dcount = 0

    for Directory,subdirectory,file in os.walk(Directorypath):

        Fcount += len(file)
        Dcount += len(subdirectory)

        print("\n Directory scanned:",Directorypath)
        print("\n Number of files :",Fcount)
        print("\n Number of subdirectory :",Dcount)
        print("scan time :",datetime.datetime.now())

def main():

    Directorypath = input("Enter Directory path :")

    schedule.every(1).minutes.do(Directoryscaner,Directorypath)

    while True:
        schedule.run_pending()
        time.sleep(1)
        
if __name__ == "__main__":
    main()
