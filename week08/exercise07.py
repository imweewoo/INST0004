#Medication Duration

#Import Libraries
from datetime import datetime, timedelta

class Prescription:
    #Set attributes
    def __init__(self):
        self.startDate = None
        self.days = 0
        self.endDate = None
        self.currentDate = None

    def getStartDate(self):
        while True:
            #Date entry + conversion to right format w/ validation
            try:
                start_date = input("Enter the start date (DD MM YYYY): ")
                self.startDate = datetime.strptime(start_date, "%d %m %Y")
                break
            except ValueError as error:
                print(f"Invalid date format: {error}")

    def getCurrentDate(self):
        while True:
            #Date entry + conversion to right format w/ validation
            try:
                current_date = input("Enter the current date (DD MM YYYY): ")
                self.currentDate = datetime.strptime(current_date, "%d %m %Y")
                #Check within the start and end date if the current date is valid
                if not self.startDate <= self.currentDate <= self.endDate:
                    raise ValueError(f"Invalid date: today's date must be between {self.startDate.strftime("%d %B %Y")} and {self.endDate.strftime("%d %B %Y")}")
                break
            except ValueError as error:
                print(f"Invalid date format: {error}")

    def getDays(self):
        while True:
            #number of days validation
            try:
                self.days = int(input("Enter the number of days (e.g., 90 days = 3 months): "))
                break
            except ValueError as error:
                print("Enter an integer")

        #Calculate enddate
        self.endDate = self.startDate + timedelta(days=self.days)


    def display(self):
        #Find days left and month estimation
        daysLeft = (self.endDate - self.currentDate).days
        months = daysLeft // 30
        days = daysLeft % 30

        #Print results
        print(f"\n===== {self.days} Days Medication Activity Tracker =====")
        print(f"Medication Start Date: {self.startDate.strftime("%d %B %Y")}")
        print(f"{self.days} Days Medication End Date: {self.endDate.strftime("%d %B %Y")}")
        print(f"Days Left for the Medication : {daysLeft} day(s)")
        print(f"Approximate Time Left to Complete Medication: {months} month(s) and {days} day(s)")
        
def main():
    #Create object and run program
    tracker = Prescription()
    tracker.getStartDate()
    tracker.getDays()
    tracker.getCurrentDate()
    tracker.display()

main()