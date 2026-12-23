import pygame


class ConnectFour:
    def __init__(self):
        self.board = self.generateBoard()

    def reset(self):
        self.board = self.generateBoard()

    def generateBoard(self):
        board = [["", "", "", "", "", "", ""],
                 ["", "", "", "", "", "", ""],
                 ["", "", "", "", "", "", ""],
                 ["", "", "", "", "", "", ""],
                 ["", "", "", "", "", "", ""],
                 ["", "", "", "", "", "", ""]]

        return board
