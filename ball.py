import pygame
import settings
import math

class Ball:
    def __init__(self):
        self.start_x = 400
        self.start_y = 300
        self.x = self.start_x
        self.y = self.start_y
        self.radius = 12
        self.color = settings.screen_color["Gold"]
        self.speed = 0
        self.target_x = self.start_x
        self.target_y = self.start_y
        self.moving = False

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)

    def shoot(self, target_x, target_y, power):
        self.target_x = target_x
        self.target_y = target_y
        self.speed = power
        self.moving = True
    def update(self):
        #movement math (dx = target_x - x, dy = target_y - y)
        if self.moving:
            dx = self.target_x - self.x
            dy = self.target_y - self.y

            distance = math.sqrt(dx**2 + dy**2)
            if distance <= self.speed:
                self.x = self.target_x
                self.y = self.target_y
                self.moving = False
            else:
                self.x += (dx/distance) * self.speed
                self.y += (dy/distance) * self.speed
    def reset(self):
        self.x = self.start_x
        self.y = self.start_y
        self.speed = 0
        self.target_x = self.start_x
        self.target_y = self.start_y
        self.moving = False
