import pygame
import random
import settings

class Goalkeeper:
    def __init__(self):
        self.width = 40
        self.height = 70
        self.y = 120
        self.color = settings.screen_color["Royal blue"]

        center_x = (settings.screen_width  - self.width) // 2
        self.positions = {
            "left": center_x - 80,
            "center": center_x,
            "right": center_x + 80,
        }
        self.direction = "center"
        self.x = self.positions[self.direction]
    def draw(self, screen):
        cx = self.x + self.width // 2
        # Head
        pygame.draw.circle(screen, (225, 175, 130), (cx, self.y + 8), 9)
        # Body / goalkeeper shirt
        pygame.draw.rect(
            screen, self.color,
            (cx - 12, self.y + 18, 24, 27)
        )
        # Arms
        pygame.draw.line(
            screen, self.color,
            (cx - 10, self.y + 23),
            (cx - 25, self.y + 42), 7
        )
        pygame.draw.line(
            screen, self.color,
            (cx + 10, self.y + 23),
            (cx + 25, self.y + 42), 7
        )
        # Legs
        pygame.draw.line(
            screen, (28, 33, 39),
            (cx - 6, self.y + 45),
            (cx - 12, self.y + 68), 7
        )
        pygame.draw.line(
            screen, (28, 33, 39),
            (cx + 6, self.y + 45),
            (cx + 12, self.y + 68), 7
        )
    def choose_direction(self):
        self.direction = random.choice(["left", "center", "right"])
        self.x = self.positions[self.direction]
        return self.direction