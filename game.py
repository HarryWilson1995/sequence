from round import Round

class Game:
    orderOfPlay = []
    currentRound = []
    winner = ""
    scoreboard = []
    players = []
    deck = []
    def __init__(self):
        self.currentRound = Round(0)