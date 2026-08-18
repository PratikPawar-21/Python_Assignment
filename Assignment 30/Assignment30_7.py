import schedule
import shutil
import os
import time
from datetime import datetime

def BackupFile():
    source = input("Enter source file path: ")
    destination = input("Enter destination folder path: ")

    if os.path.exists(source) and os.path.isdir(destination):

        filename = os.path.basename(source)
        name, ext = os.path.splitext(filename)

        current_time = datetime.now().strftime("%d_%m_%Y_%H_%M_%S")
        backup_name = f"{name}_{current_time}{ext}"

        backup_path = os.path.join(destination, backup_name)

        shutil.copy(source, backup_path)

        logfile = os.path.join(destination, "backup_log.txt")

        with open(logfile, "a") as fobj:
            log = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
            fobj.write(f"Backup completed successfully at {log}\n")

        print("Backup completed successfully.")

    else:
        print("Invalid source file or destination folder.")

def main():
    schedule.every().hour.do(BackupFile)

    print("Backup Scheduler Started...")

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()