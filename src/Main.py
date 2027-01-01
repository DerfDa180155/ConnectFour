import pygame

import ConnectFour
import Button

class main:
    def __init__(self):
        pygame.init()
        pygame.display.init()

        pygame.display.gl_set_attribute(pygame.GL_ACCELERATED_VISUAL, 0)
        pygame.display.gl_set_attribute(pygame.GL_DOUBLEBUFFER, 1)

        self.windowWidth = 1500
        self.windowHeight = 1500

        self.screen = pygame.display.set_mode((self.windowWidth, self.windowHeight), pygame.GL_DOUBLEBUFFER | pygame.RESIZABLE)
        pygame.display.set_caption("Connect Four by David Derflinger")

        self.clock = pygame.time.Clock()
        self.running = True

        self.connectfour = ConnectFour.ConnectFour()

        self.run()

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT: # Quit the Game
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE: # Quit the Game
                        self.running = False

            self.windowWidth = self.screen.get_width()
            self.windowHeight = self.screen.get_height()

            self.screen.fill((50, 50, 50))

            buttons = self.drawBoard(200, 200, 1100)

            boardButtons = []

            counter = 0
            for locations in buttons:
                boardButtons.append(Button.Button(self.screen, locations[0], locations[1], 10, 10, (255,255,255), str(counter)))
                counter += 1

            for button in boardButtons:
                button.draw()
                if button.clicked(0, 0, [0]):
                    print(button.onClick)


            pygame.display.flip()
            self.clock.tick(60)


    def drawBoard(self, x, y, boardSize):
        buttons = []
        size = boardSize / len(self.connectfour.board)
        for i in range(len(self.connectfour.board)):
            for j in range(len(self.connectfour.board[0])):
                posX = j * size + size / 2 + x
                posY = i * size + size / 2 + y
                match self.connectfour.board[i][j]:
                    case "":
                        pygame.draw.circle(self.screen, (150, 150, 150), (posX, posY), size/3)
                    case "r":
                        pygame.draw.circle(self.screen, (200, 0, 0), (posX, posY), size/3)
                    case "y":
                        pygame.draw.circle(self.screen, (200, 200, 0), (posX, posY), size/3)

                if i == 0:
                    buttons.append((posX, posY))

        return buttons


if __name__ == "__main__":
    main()
