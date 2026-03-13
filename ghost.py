import pygame
import random
from collections import deque
from maze import TILE_SIZE


class Ghost:

    def __init__(self,x,y,color):
        self.x = x
        self.y = y
        self.speed = 1
        self.color = color

    def get_tile(self):

        col = int(self.x // TILE_SIZE)
        row = int(self.y // TILE_SIZE)

        return row, col


    def bfs_next_step(self, maze, target_row, target_col):

        start_row, start_col = self.get_tile()

        queue = deque()
        queue.append((start_row,start_col))

        visited = set()
        visited.add((start_row,start_col))

        parent = {}

        directions = [
            (1,0),(-1,0),(0,1),(0,-1)
        ]

        while queue:

            r,c = queue.popleft()

            if (r,c) == (target_row,target_col):
                break

            for dr,dc in directions:

                nr = r + dr
                nc = c + dc

                if (nr,nc) in visited:
                    continue

                if nr < 0 or nr >= maze.rows:
                    continue

                if nc < 0 or nc >= maze.cols:
                    continue

                if maze.layout[nr][nc] == "#":
                    continue

                visited.add((nr,nc))
                parent[(nr,nc)] = (r,c)

                queue.append((nr,nc))

        current = (target_row,target_col)

        if current not in parent:
            return start_row,start_col

        while parent[current] != (start_row,start_col):
            current = parent[current]

        return current


    def move(self, maze, player):

        player_col = int(player.x // TILE_SIZE)
        player_row = int(player.y // TILE_SIZE)

        next_row, next_col = self.bfs_next_step(
            maze,
            player_row,
            player_col
        )

        target_x = next_col * TILE_SIZE + TILE_SIZE//2
        target_y = next_row * TILE_SIZE + TILE_SIZE//2

        dx = target_x - self.x
        dy = target_y - self.y

        if abs(dx) > self.speed:
            dx = self.speed if dx > 0 else -self.speed

        if abs(dy) > self.speed:
            dy = self.speed if dy > 0 else -self.speed

        self.x += dx
        self.y += dy


    def draw(self,screen):

        pygame.draw.rect(
            screen,
            self.color,
            (self.x,self.y,20,20)
        )

    def collide(self,player,quantum):
        pass



class MeasurementGhost(Ghost):

    def __init__(self,x,y):
        super().__init__(x,y,(255,80,80))

    def collide(self,player,quantum):

        dx = player.x - self.x
        dy = player.y - self.y

        if abs(dx) < 20 and abs(dy) < 20:

            return "GAME_OVER"



class MysteriousOperatorGhost(Ghost):

    def __init__(self,x,y):
        super().__init__(x,y,(200,80,255))

    def collide(self,player,quantum):

        dx = player.x - self.x
        dy = player.y - self.y

        if abs(dx) < 20 and abs(dy) < 20:

            gate = random.choice(["H","X","Z","S"])
            quantum.apply_gate(gate)

            return "STATE_CHANGED"