import pygame

TILE_SIZE = 40

class Maze:

    def __init__(self, filename):

        with open(filename,"r") as f:
            self.layout = [list(line.strip("\n")) for line in f]

        self.rows = len(self.layout)
        self.cols = len(self.layout[0])

    def draw(self, screen, font):

        for r in range(self.rows):
            for c in range(self.cols):

                tile = self.layout[r][c]

                x = c * TILE_SIZE
                y = r * TILE_SIZE

                if tile == "#":
                    pygame.draw.rect(screen,(70,70,70),(x,y,TILE_SIZE,TILE_SIZE))

                elif tile in ["H","X","Z","S","T"]:
                    pygame.draw.rect(screen,(150,200,255),(x,y,TILE_SIZE,TILE_SIZE))
                    text = font.render(tile,True,(0,0,0))
                    screen.blit(text,(x+12,y+8))

    def is_wall(self,x,y):

        col = int(x // TILE_SIZE)
        row = int(y // TILE_SIZE)

        return self.layout[row][col] == "#"

    def get_tile(self,x,y):

        col = int(x // TILE_SIZE)
        row = int(y // TILE_SIZE)

        return self.layout[row][col]

    def clear_tile(self,x,y):

        col = int(x // TILE_SIZE)
        row = int(y // TILE_SIZE)

        self.layout[row][col] = " "

    def find_player_start(self):

        for r in range(self.rows):
            for c in range(self.cols):

                if self.layout[r][c] == "P":

                    self.layout[r][c] = " "

                    return (
                        c*TILE_SIZE + TILE_SIZE//2,
                        r*TILE_SIZE + TILE_SIZE//2
                    )