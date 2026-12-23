
import pygame

from settings import *
from player import Player
from monster import Monster
from coins import Coins
from weapon import Weapon

# Initialise pygame
pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("SHADOW ESCAPE")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)


# Create game objects
player = Player()
monster = Monster()
coins = Coins()
weapon = Weapon()

exit_door = pygame.Rect(740, 30, 40, 60)

collected = 0
game_over = False
won = False

running = True


# Main game loop
while running:

    clock.tick(FPS)

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # Game logic
    if not game_over and not won:

        keys = pygame.key.get_pressed()

        player.move(keys, screen.get_rect())

        collected += coins.collect(player)

        monster.chase(player)

        if player.rect.colliderect(monster.rect):
            game_over = True

        if collected == COIN_AMOUNT:
            if player.rect.colliderect(exit_door):
                won = True

    # Drawing
    screen.fill(BLACK)

    # Exit door
    door_colour = GREEN if collected == COIN_AMOUNT else RED
    pygame.draw.rect(screen, door_colour, exit_door)

    # Coins
    coins.draw(screen)

    # Player
    player.draw(screen)

    #Gun
    weapon.draw(screen, player)

    # Monster
    monster.draw(screen)


    # Score
    score_text = font.render(
        f"Coins: {collected}/{COIN_AMOUNT}",
        True,
        WHITE
    )

    screen.blit(score_text, (20, 15))

    # Game over screen
    if game_over:

        message = font.render(
            "GAME OVER! The monster caught you!",
            True,
            RED
        )

        screen.blit(message, (100, 280))

    # Win screen
    if won:

        message = font.render(
            "YOU ESCAPED! YOU WIN!",
            True,
            GREEN
        )

        screen.blit(message, (200, 280))

    pygame.display.flip()


pygame.quit()
