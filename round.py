class Round:
    minimumPlay = ""
    minimumHandLength = ""
    number = ""
    firstPlayer = ""
    discardPile = []
    def __init__(self, number):
        if self.number == 0:
            self.minimumPlay = 1
            self.minimumHandLength = 3
        elif self.number == 1:
            self.minimumPlay = 2
            self.minimumHandLength = 3
        elif self.number == 2:
            self.minimumPlay = 1
            self.minimumHandLength = 4
        elif self.number == 3:
            self.minimumPlay = 2
            self.minimumHandLength = 4
        elif self.number == 4:
            self.minimumPlay = 1
            self.minimumHandLength = 5
        elif self.number == 5:
            self.minimumPlay = 2
            self.minimumHandLength = 5
        else:
            return NameError("invalid round type")