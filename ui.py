import pygame

def draw_probabilities(screen,quantum,font):

    p0,p1 = quantum.probabilities()

    text = font.render(
        f"P(0)={p0:.2f}  P(1)={p1:.2f}",
        True,
        (255,255,255)
    )

    screen.blit(text,(20,20))


def draw_timer(screen,time_left,font):

    text = font.render(
        f"Time: {int(time_left)}",
        True,
        (255,255,0)
    )

    screen.blit(text,(20,50))


def draw_bloch(screen,quantum):

    x,y,z = quantum.bloch_coordinates()

    center = (750,120)
    radius = 60

    pygame.draw.circle(screen,(200,200,200),center,radius,2)

    px = center[0] + int(radius*x)
    py = center[1] - int(radius*z)

    pygame.draw.line(screen,(255,0,0),center,(px,py),3)