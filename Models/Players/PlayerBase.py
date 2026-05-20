from abc import ABC, abstractmethod

from Models.PieceColour import PieceColour

class PlayerBase(ABC):
    def __init__(self, colour:PieceColour):
        self.colour = colour

    @abstractmethod
    def DoMove(self):
        pass