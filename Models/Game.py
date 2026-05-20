# from typing import List

from Models.Board import Board
from Models.Players.PlayerBase import PlayerBase

class Game:
    def __init__(self, player1:PlayerBase, player2:PlayerBase, boardSize:int = 8):
        self.board = Board(size=boardSize)
        self.player1 = player1
        self.player2 = player2

    def StartGame(self):
        # players:List[PlayerBase] = [self.player1, self.player2]
        # turn = 1
        self.board.DrawBoard()
