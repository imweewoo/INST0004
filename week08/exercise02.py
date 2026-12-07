#Exclusive Members Club

import sys

class SecurityPass:

    #Import modules and set variables
    import random
    members = {}
    guest_logins = 0
    max_guest = 3

    def checkLogin(self, username, password):
        #Check if username and password are empty
        if username == "" or password == "":
            print("Username and Password cannot be empty.")

            while True:
                #Answer input validation
                try:
                    answer = input("Invalid option! Would you like to see the main menu again? (Y/N): ").strip().lower()
                    if answer != "y" and answer != "n":
                        raise ValueError(f"Please enter either Y/N ")
                    break
                except ValueError as error:
                    print(error)

                if answer == "y":
                    return
                elif answer == "n":
                    print("Goodbye and Good Luck!!")
                    sys.exit()

        isGuest = username.lower() == "guest"

        #Already a member of the club
        if username in SecurityPass.members:
            if SecurityPass.members[username] == password:
                self.allocateSecurity(username, isGuest)
            else:
                print("Login failed. Incorrect password.")
            return

        #Not a member
        print("Login failed. You're not a member of the exclusive club.")

        while True:
            #Answer validation
            try:
                answer = input("Do you want to register (Y/N): ").strip().lower()
                if answer != "y" and answer != "n":
                    raise ValueError(f"Please enter either Y/N ")
                break
            except ValueError as error: 
                print(error)
        #Want to continue, check if guest numbers are full, then allocate security passes
        if answer == "y":
            if isGuest and SecurityPass.guest_logins >= SecurityPass.max_guest:
                print("Sorry, all three guest places for today have been taken.")
                return
            SecurityPass.members[username] = password
            self.allocateSecurity(username, isGuest)
            print("The user database is now updated.")
        elif answer == "n":
            print("Goodbye! Please do visit our club again!!")

    def allocateSecurity(self, username, isGuest):
        #Check if guest and allocate guest pass if so
        if isGuest == "guest":
            if SecurityPass.guest_logins >= SecurityPass.max_guest:
                print("Sorry, all three guest places for today have been taken.")
                return
            SecurityPass.guest_logins += 1
            level = self.random.randint(1, 3)
            print(f"Welcome, {username}, you are now a guest member of the exclusive club!")
            print("Your guest security number is: ", level)
        #Normal security pass for members
        else:
            level = self.random.randint(4, 200)
            print(f"Welcome, {username}, you are now a member of the exclusive club!")
            print("Your security number is: ", level)

class Members(SecurityPass):
    """Exclusive Club Network 5* Registered Club Members Only."""
    def __init__(self, username, password):
        self.username = username
        self.password = password

        self.checkLogin(self.username, self.password)

def main():
    print(Members.__doc__)

    while True: 
        print("To exit the program enter (finish or 0)")
        username = input("Enter Username: ").strip()
        if username.lower() == "finish":
            print("You are exiting the program!")
            input("Press the enter key to exit the program.")
            print("Thank you for visiting!")
            sys.exit()

        password = input("Enter Password: ").strip()
        if password == "0":
            print("You are exiting the program!")
            input("Press the enter key to exit the program.")
            print("Thank you for visiting!")
            sys.exit()

        member = Members(username, password)

main()
        

