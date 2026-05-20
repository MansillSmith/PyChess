from abc import ABC, abstractmethod

class PlayerBase(ABC):

    @abstractmethod
    def DoMove(self):
        pass