
import pygame
import math
from settings import RED, MONSTER_SPEED


class Monster:

    def __init__(self):
        self.rect = pygame.Rect(700, 500, 35, 35)

    def chase(self, player):

        dx = player.rect.centerx - self.rect.centerx
        dy = player.rect.centery - self.rect.centery

        distance = math.hypot(dx, dy)

        if distance > 0:
            self.rect.x += round(dx / distance * MONSTER_SPEED)
            self.rect.y += round(dy / distance * MONSTER_SPEED)

    def draw(self, screen):
        pygame.draw.rect(screen, RED, self.rect)
