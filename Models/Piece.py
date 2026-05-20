from Models.PieceColour import PieceColour


class Piece:
    def __init__(self, symbol:str, colour:PieceColour):
        self.symbol = symbol
        self.colour = colour