#Casino Roulette

#Import modules
import random

class CasinoGame:
    humanList = []
    machineList = []

    #Constructor
    def __init__(self, rolls):
        self.rolls = rolls
        self.humRoll(self.rolls)
        self.sysRoll(self.rolls)

    #Human Operations
    def humRoll(self, rolls):
        print("****** HUMAN PLAY ****")
        count = 1
        while count <= rolls:
            while True:
                #Roll validation
                try:
                    entry = int(input(f"HUMAN Enter throw rolling to a number [{count}]: "))
                    if entry < 1 or entry > 10:
                        raise ValueError(f"Enter a value 1-10")
                    break
                except ValueError as error:
                    if "invalid literal" in str(error):
                        print("Enter an integer")
                    else: 
                        print(error)

            #Find value and add to list
            CasinoGame.humanWins(entry)
            print(f"HUMAN rolled: {entry}")
            print("List of HUMAN winnings", CasinoGame.humanList)
            count += 1

    @classmethod
    def humanWins(cls, roll):
        #Build winnings dictionary
        winnings = {}
        for i in range(1,11):
            winnings[i] = i*1000

        cls.humanList.append(winnings[roll])
        return CasinoGame.totalWins(cls.humanList)

    #Find total human wins
    @staticmethod
    def totalWins(winList):
        total = sum(winList)
        CasinoGame.takeHomeWin(total)
        return total

    #Print message
    @staticmethod
    def takeHomeWin(total):
        print(f"The total sum won by HUMAN is: {total}")

    #Machine operations
    def sysRoll(self, rolls):
        print("****** SYSTEM PLAY ****")

        #Get rolls
        for i in range(1,rolls+1):
            print(f"SYSTEM throw rolling to a number [{i}]" )
            roll = random.randint(1,11)
            CasinoGame.sysWins(roll)
            print("System rolled:", roll)
            print("List of SYSTEM winnings", CasinoGame.machineList)

    @classmethod
    def sysWins(cls, roll):
        #Build winnings dictionary
        winnings = {}
        for i in range(1,11):
            winnings[i] = i*1000

        cls.machineList.append(winnings[roll])
        return CasinoGame.sysTotalWins(cls.machineList)

    @staticmethod
    def sysTotalWins(winList):
        total = sum(winList)
        return CasinoGame.sysTakeHomeWin(total)
    def sysTakeHomeWin(total):
        print(f"The total sum won by SYSTEM is: {total}")

    #Find winner
    def GameWinner(self):
        #find totals
        human = sum(CasinoGame.humanList)
        machine = sum(CasinoGame.machineList)

        #Print outcome
        if human > machine:
            print(f"Human Won by a Margin of £{human - machine}")
        elif machine > human:
            print(f"Machine Won by a Margin of £{machine - human}")
        else:
            print(f"It is a tie between human: £{human} and machine £{machine}.")

def main():
    #Ask for number of rolls
    while True:
        #Roll number validation
        try:
            numRoll = int(input(f"Enter the allocated spin off number: "))
            if numRoll < 0:
                raise ValueError(f"Enter a positive value")
            break
        except ValueError as error:
            if "invalid literal" in str(error):
                print("Enter an integer")
            else: 
                print(error)

    #Create object and start game
    game = CasinoGame(numRoll)
    game.GameWinner()

main()

    
