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

    def place(self, x, color):
        if self.board[0][x] != "":
            return False

        y = 0
        while y < 5 and self.board[y+1][x] == "":
            y += 1

        self.board[y][x] = color

        return True

    def update(self):
        for x in range(len(self.board[0])):
            for y in range(len(self.board)-1, -1, -1):
                if self.board[y][x] != "" and y > 5:
                    if self.board[y-1][x] == "":
                        self.board[y-1][x] = self.board[y][x]
                        self.board[y][x] = ""
