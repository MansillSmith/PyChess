class Board:
    def __init__(self, size:int = 8):
        self.size = size
        self.boardArray = [[None for _ in range(size)] for _ in range(size)]

    def DrawBoard(self):
        topLine = " -"*self.size
        print(topLine)
        for _ in range(self.size):
            line:str = "|"
            for _ in range(self.size):
                line += " |"
            print(line)
            print(topLine)
