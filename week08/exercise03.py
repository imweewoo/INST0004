#Card Game

#Import libraries
import random

class Card:
    #Constructor
    def __init__(self, value, suit):
        self.value = value
        self.suit = suit

    #Return the suit and value
    def __str__(self):
        return f"{self.value} of {self.suit}"

class Deck(Card):
    def __init__(self):
        self.cards = []
        card_face = ["Jack", "Queen", "King", "Ace"]

        #Assign correct card face values ie special values
        for num in range(1,14):
            # Turn 1, 11, 12 and 13 into the picture cards from the list
            if num == 1:
                value = card_face[3]   # Ace
            elif num == 11:
                value = card_face[0]   # Jack
            elif num == 12:
                value = card_face[1]   # Queen
            elif num == 13:
                value = card_face[2]   # King
            else:
                value = num          # 2 to 10

            #Populate deck
            for i in range(4):
                if i == 0:
                    suit = "Hearts"
                elif i == 1:
                    suit = "Clubs"
                elif i == 2:
                    suit = "Diamonds"
                else:
                    suit = "Spades"
                self.cards.append(Card(value, suit))

        #Deck created and shuffle cards
        self.shuffle()

    #Shuffle deck
    def shuffle(self):
        random.shuffle(self.cards)
        return self.cards

    def deal(self):
        if len(self.cards) == 0:
            print("Deck is empty.")
            return None

        #Remove top card
        return self.cards.pop()

class Dealer(Deck):

    def __init__(self, deck):
        super().__init__()
        self.deck = deck

    def getDealCard(self):
        return self.deck.deal()

    def isEmpty(self):
        if len(self.deck.cards) == 0:
            return True
        else:
            return False

def main():
    #Create deck instance to get cards and deck shuffled
    deck = Deck()

    #Then create dealer
    dealer = Dealer(deck)

    #Deal a card and check if it worked and show result
    if not dealer.isEmpty():
        card = dealer.getDealCard()
        if card != None: 
            print("Deal is dealt from.")
            print(f"The dealer dealt {card}")

main()