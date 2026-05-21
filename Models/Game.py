# from typing import List

from Models.Board import Board
from Models.Piece import Piece
from Models.PieceColour import PieceColour
from Models.Players.PlayerBase import PlayerBase

class Game:
    def __init__(self, player1:PlayerBase, player2:PlayerBase, boardSize:int = 8):
        self.board = Board(size=boardSize)
        self.player1 = player1
        self.player2 = player2

    def InitBoard(self):
        if self.board.size != 8:
            raise NotImplementedError(f"Board can only be made for board size 8!")
        else:
            # put pawns on the second and second to last row
            pawns = [(1, "♙", PieceColour.WHITE), (self.board.size-2, "♟", PieceColour.BLACK)]

            black = ['♜','♞','♝','♛','♚','♝','♞','♜']
            white = ['♖','♘','♗','♕','♔','♗','♘','♖']

            for p in pawns:
                for index, item in enumerate(self.board.boardArray[p[0]]):
                    newPiece = Piece(p[1], p[2])
                    self.board.boardArray[p[0]][index] = newPiece

            for i in range(self.board.size):
                self.board.boardArray[0][i] = Piece(white[i], PieceColour.WHITE)
            for i in range(self.board.size):
                self.board.boardArray[self.board.size - 1][i] = Piece(black[i], PieceColour.BLACK)


    def StartGame(self):
        # players:List[PlayerBase] = [self.player1, self.player2]
        # turn = 1
        self.board.DrawBoard()
