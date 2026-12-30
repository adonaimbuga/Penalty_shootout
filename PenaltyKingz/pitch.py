
import pygame
import settings

def draw_pitch(screen):
    green = settings.screen_color["Pitch green"]
    white = settings.screen_color["Chalk white"]
    gold = settings.screen_color["Gold"]

    screen.fill(green)

    # Subtle alternating turf stripes
    stripe = (34, 119, 65)
    for y in range(30, 570, 60):
        pygame.draw.rect(screen, stripe, (30, y, 740, 30))

    # Outer boundary
    pygame.draw.rect(screen, white, (30, 30, 740, 540), 4)

    # Halfway line and centre circle
    pygame.draw.line(screen, white, (30, 300), (770, 300), 3)
    pygame.draw.circle(screen, white, (400, 300), 65, 3)
    pygame.draw.circle(screen, white, (400, 300), 5)

    # Penalty area
    pygame.draw.rect(screen, white, (200, 90, 400, 180), 3)

    # Goal area
    pygame.draw.rect(screen, white, (280, 90, 240, 65), 3)

    # Goal frame and net
    pygame.draw.rect(screen, white, (300, 35, 200, 55), 4)

    for x in range(315, 500, 20):
        pygame.draw.line(screen, white, (x, 38), (x, 88), 1)

    for y in range(50, 90, 12):
        pygame.draw.line(screen, white, (303, y), (497, y), 1)

    # Penalty spot
    pygame.draw.circle(screen, gold, (400, 240), 5)

    # Penalty arc
    pygame.draw.arc(screen, white, (335, 205, 130, 100), 0, 3.14, 3)

