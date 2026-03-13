import pygame

class Player:

    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.size = 12
        self.speed = 4

    def draw(self,screen,quantum):

        p0,p1 = quantum.probabilities()

        r = int(255*p1)
        b = int(255*p0)
        g = 50

        pygame.draw.circle(
            screen,
            (r,g,b),
            (int(self.x),int(self.y)),
            self.size
        )

    def move(self,dx,dy,maze):

        new_x = self.x + dx*self.speed
        new_y = self.y + dy*self.speed

        if not (maze.is_wall(new_x + self.size, new_y + self.size)
                or maze.is_wall(new_x - self.size, new_y + self.size)
                or maze.is_wall(new_x + self.size, new_y - self.size)
                or maze.is_wall(new_x - self.size, new_y - self.size)):

            self.x = new_x
            self.y = new_y