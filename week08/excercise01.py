#Tuberculosis Treatment

class DrugRegimen:
    #Pick prescription based on symptoms
    def drugRegimen(self, menu):
        if 4 in menu or 5 in menu:
            print("Prescribed Drug Regimen (9 Months):")
            print("1. Rifinah")
            print("2. Pyridoxine")
            print("3. Ethambutol")
            return
        elif len(menu) > 0:
            print("Prescribed Drug Regimen (6 Months):")
            print("1. Rifinah")
            print("2. Pyridoxine")
            print("3. Pyrazinamide")
            print("4. Ethambutol")
        else:
            print("No symptoms selected, so no drug regimen prescribed.")

class TuberculosisTreatment(DrugRegimen): 

    menu = []

    def __init__(self):
        DrugRegimen.__init__(self)

    def menuOption(self):
        while True:
            #Menu output
            print("*** Please select an option ***")
            print("1: Itching and skin rashes")
            print("2: Feeling nauseous")
            print("3: Stomach-ache")
            print("4: Nausea or vomiting")
            print("5: Abdominal pain")
            print("6: Exit")

            while True:
                #Option validation for integer
                try:
                    option = int(input("Please select a symptom: "))
                    break
                except ValueError as error:
                    if "invalid literal" in str(error):
                        print("Enter an integer")

            #Option appending
            if option == 1:
                print("Symptom: Itching and skin rashes")
                self.menu.append(option)
            elif option == 2:
                print("Symptom: Feeling nauseous")
                self.menu.append(option)
            elif option == 3:
                print("Symptom: Stomach-ache")
                self.menu.append(option)
            elif option == 4:
                print("Symptom: Nausea or vomiting")
                self.menu.append(option)
            elif option == 5:
                print("Symptom: Abdominal pain")
                self.menu.append(option)
            elif option == 6:
                print("You are exiting. Thank you!")
                break
            else:
                print("Symptom NOT in main menu option!")
                self.displayOptions()
                return

        #Show list of symptoms
        self.menuList()

        #Determine prescription
        self.drugRegimen(self.menu)

    def menuList(self):
        print(f"The selected symptoms are: {self.menu}")

    def displayOptions(self):
        answer = input("Invalid option! Would you like to see the main menu again? (Y/N): ").strip().lower()
        if answer == "y":
            self.menuOption()
        elif answer == "n":
            print("Goodbye and Good Luck!!")
            self.menuList()
        else:
            #Ask again if invalid input
            print("Please enter either Y or N")
            self.displayOptions()

def main():
    #Create object
    treatment = TuberculosisTreatment()
    treatment.menuOption()

main()