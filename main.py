import pygame
import time
import numpy as np

from quantum import QuantumState
from player import Player
from ghost import MeasurementGhost, MysteriousOperatorGhost
from maze import Maze
from ui import draw_probabilities, draw_bloch, draw_timer

pygame.init()

screen = pygame.display.set_mode((900,600))
font = pygame.font.SysFont(None,30)

maze = Maze("maze_layout.txt")

start_x,start_y = maze.find_player_start()

player = Player(start_x,start_y)

quantum = QuantumState()

ghosts = [
    MeasurementGhost(400,200),
    MysteriousOperatorGhost(200,300)
]


# Target quantum state |+>
TARGET_STATE = np.array([
    1/np.sqrt(2),
    1/np.sqrt(2)
])


TIME_LIMIT = 60
start_time = time.time()

clock = pygame.time.Clock()
running = True
game_over = False


while running:

    current_time = time.time()
    time_left = TIME_LIMIT - (current_time - start_time)

    if time_left <= 0:
        game_over = True


    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False


    keys = pygame.key.get_pressed()

    if not game_over:

        if keys[pygame.K_LEFT]:
            player.move(-1,0,maze)

        if keys[pygame.K_RIGHT]:
            player.move(1,0,maze)

        if keys[pygame.K_UP]:
            player.move(0,-1,maze)

        if keys[pygame.K_DOWN]:
            player.move(0,1,maze)


    tile = maze.get_tile(player.x,player.y)

    if tile in ["H","X","Z","S","T"]:
        quantum.apply_gate(tile)
        maze.clear_tile(player.x,player.y)


    # ---- WIN CONDITION USING PHASE + PROBABILITY ----

    fidelity = quantum.fidelity(TARGET_STATE)

    if fidelity > 0.99 and not game_over:
        print("YOU WIN")
        running = False


    # ---- GHOSTS ----

    for g in ghosts:

        g.move(maze, player)
        result = g.collide(player,quantum)

        if result == "GAME_OVER":
            game_over = True


    # ---- DRAWING ----

    screen.fill((30,30,40))

    maze.draw(screen,font)
    player.draw(screen,quantum)

    for g in ghosts:
        g.draw(screen)


    draw_probabilities(screen,quantum,font)
    draw_timer(screen,time_left,font)
    draw_bloch(screen,quantum)


    # ---- DISPLAY PHASE ----

    phase0, phase1 = quantum.phases()

    phase_text = font.render(
        f"Phase α: {phase0:.2f}   Phase β: {phase1:.2f}",
        True,
        (200,200,255)
    )

    screen.blit(phase_text,(20,80))


    fidelity_text = font.render(
        f"Fidelity: {fidelity:.3f}",
        True,
        (200,255,200)
    )

    screen.blit(fidelity_text,(20,110))


    if game_over:
        text = font.render("GAME OVER",True,(255,0,0))
        screen.blit(text,(400,300))


    pygame.display.update()
    clock.tick(60)


pygame.quit()