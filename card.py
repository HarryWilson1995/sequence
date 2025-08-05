class Card:
    suit = ""
    number = ""
    isFaceUp = False
    value = ""
    wildCard = False
    def __init__(self, suit, number):
        self.suit = suit
        self.number = number
        self.isFaceUp = False
        if number == "A":
            self.value = 10
        elif number == "J" or number == "Q" or number == "K":
            self.value = 10
        elif number == "2" and (suit == "spades" or suit == "clubs"):
            self.value = 22
            self.wildCard = True
        elif number == "Joker":
            self.value = 22
            self.wildCard = True
        else:
            self.value = int(number)