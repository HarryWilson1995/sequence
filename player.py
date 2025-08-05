from hand import Hand 

class Player:
    score = ""
    winner = False
    hand = {}
    name = ""
    def __init__(self, name, score):
        self.hand = Hand()
        self.name = name
        self.score = score