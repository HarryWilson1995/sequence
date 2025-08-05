import random
from card import Card
class Deck:
    cards = []
    isShuffled = False
    def __init__(self):
        self.cards = []
        suits = ['hearts', 'diamonds', 'clubs', 'spades']
        ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
        for i in range(2):
            self.cards.append(Card("Joker", "Joker"))
            self.cards.append(Card("Joker", "Joker"))
            for suit in suits:
                for rank in ranks:
                    self.cards.append(Card(suit, rank))

    def shuffle(self):
        tuples_list = [(card.suit, card.number) for card in self.cards]
        random.shuffle(tuples_list)
        self.cards = [Card(suit, number) for suit, number in tuples_list]
        self.isShuffled = True

    def dealCards(self, playerCount):
        # will build later
        return
        
    def drawCard(self):
        self.cards.pop(0)



