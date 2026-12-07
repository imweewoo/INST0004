#Character Counting using Inheritance

class CharacterCounter:
    def __init__(self):
        #Create private key
        self.__key = ""
        self.__count = 0

    def setKey(self, key):
        self.__key = key

    def setCount(self, count):
        self.__count = count

    def getCount(self):
        return self.__count

    def Observe(self, observe):
        if self.__key == observe:
            self.__count += 1
        return self.__count

class CharCounterTest(CharacterCounter):

    def __init__(self, dotCounter, starCounter):
        super().__init__()
        self._dotCounter = dotCounter
        self._starCounter = starCounter

    def display(self, dotCounter, starCounter):
        sentence = input("Input a line of characters: ")

        #Loop and check for sentinel -1
        while sentence != "-1":
            #Count dots
            self.setKey(dotCounter)
            self.setCount(0)

            #Loop and look for dots
            for i in range(len(sentence)):
                self.Observe(sentence[i])

            print(f"The {dotCounter} appears {self.getCount()} time(s)")

            #Count stars
            self.setKey(starCounter)
            self.setCount(0)

            #Loop and look for stars
            for i in range(len(sentence)):
                self.Observe(sentence[i])

            print(f"The {starCounter} appears {self.getCount()} time(s)")

            sentence = input("Input a line of characters: ")

        print("Goodbye!")

def main():
    dotCounter = "."
    starCounter = "*"

    #Create objects and run counter
    counterTest = CharCounterTest(dotCounter, starCounter)
    counterTest.display(dotCounter, starCounter)

main()