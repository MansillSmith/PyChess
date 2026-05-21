from typing import List, Optional

from Models.Piece import Piece


class Board:
    def __init__(self, size:int = 8):
        self.size = size
        self.boardArray:List[List[Optional[Piece]]] = [[None for _ in range(size)] for _ in range(size)]

    def DrawBoard(self):
        topLine = "+──"*self.size + "+"
        print(topLine)
        for i in range(self.size):
            line:str = "|"
            for j in range(self.size):
                symbol = self.boardArray[i][j]
                if symbol is None:
                    line += "  "
                else:
                    line += symbol.symbol
                line += "|"
            print(line)
            print(topLine)
