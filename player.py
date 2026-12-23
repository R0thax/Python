
import pygame
from settings import BLUE, PLAYER_SPEED


class Player:

    def __init__(self):
        self.rect = pygame.Rect(50, 50, 30, 30)

    def move(self, keys, screen_rect):

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.rect.y -= PLAYER_SPEED

        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.rect.y += PLAYER_SPEED

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rect.x -= PLAYER_SPEED

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rect.x += PLAYER_SPEED

        self.rect.clamp_ip(screen_rect)

    def draw(self, screen):
        pygame.draw.rect(screen, BLUE, self.rect)
