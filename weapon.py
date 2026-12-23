import math
import pygame
from settings import RED, PROJ_SPEED


class Weapon:

    def __init__(self):

        # Gun dimensions
        self.gun_sprite = pygame.Rect(0, 0, 25, 10)

        # Bullet
        self.bullet = None
        self.direction = None

    def draw(self, screen, player):

        # Position gun next to player
        self.gun_sprite.center = (
            player.rect.centerx + 20,
            player.rect.centery
        )

        pygame.draw.rect(screen, RED, self.gun_sprite)

        # Draw bullet
        if self.bullet is not None:
            pygame.draw.circle(
                screen,
                RED,
                (round(self.bullet.x), round(self.bullet.y)),
                5
            )

    def shoot_bullet(self, player, monster, keys):

        # Shoot when R is pressed and no bullet exists
        if keys[pygame.K_x] and self.bullet is None:

            # Calculate direction towards monster
            player_pos = pygame.Vector2(player.rect.center)
            monster_pos = pygame.Vector2(monster.rect.center)

            self.direction = monster_pos - player_pos

            # Avoid division by zero
            if self.direction.length() == 0:
                return

            self.direction = self.direction.normalize()

            # Set bullet starting position
            self.bullet = pygame.Vector2(player.rect.center)

        # Move bullet
        if self.bullet is not None:
            self.bullet += self.direction * PROJ_SPEED