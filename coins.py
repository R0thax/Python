
import pygame
import random
from settings import WIDTH, HEIGHT, GOLD, COIN_AMOUNT


class Coins:

    def __init__(self):

        self.items = []

        for i in range(COIN_AMOUNT):

            x = random.randint(50, WIDTH - 100)
            y = random.randint(50, HEIGHT - 100)

            self.items.append(pygame.Rect(x, y, 15, 15))

    def collect(self, player):

        collected = 0

        for coin in self.items[:]:

            if player.rect.colliderect(coin):
                self.items.remove(coin)
                collected += 1

        return collected

    def draw(self, screen):

        for coin in self.items:
            pygame.draw.circle(screen, GOLD, coin.center, 9)
