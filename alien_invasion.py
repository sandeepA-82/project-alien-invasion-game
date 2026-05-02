import pygame
from pygame.sprite import Group

from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard
from button import Button
from ship import Ship
import game_functions as gf
from bullet import Bullet

def run_game():
    # Initialize pygame, settings, and screen object.
    pygame.init()
    ai_settings = Settings()
    screen = pygame.display.set_mode(
        (ai_settings.screen_width, ai_settings.screen_height)
    )
    pygame.display.set_caption("Alien Invasion")

    

    # Make the Play button.
    play_button = Button(ai_settings, screen, "Play")

    # Create an instance to store game statistics and the scoreboard.
    stats = GameStats(ai_settings)
    sb = Scoreboard(ai_settings, screen, stats)

    # Make a ship, a group of bullets, and a group of aliens.
    ship = Ship(ai_settings, screen)
    bullets = Group()
    aliens = Group()

    # Create the fleet of aliens.
    gf.create_fleet(ai_settings, screen, ship, aliens)

    # Display welcome screen once
    show_welcome_screen(screen)

    # Start the main loop for the game.
    while True:
        gf.check_events(
            ai_settings, screen, stats, sb, play_button, ship, aliens, bullets
        )

        if stats.game_active:
            ship.update()
            gf.update_bullets(ai_settings, screen, stats, sb, ship, aliens, bullets)
            gf.update_aliens(ai_settings, screen, stats, sb, ship, aliens, bullets)

        gf.update_screen(
            ai_settings, screen, stats, sb, ship, aliens, bullets, play_button
        )

def show_welcome_screen(screen):
    font = pygame.font.SysFont(None, 60)
    welcome_text = font.render("Welcome to Alien Invasion!", True, (0, 255, 0))
    instruction_text = pygame.font.SysFont(None, 36).render(
        "Click 'Play' to start the game", True, (255, 255, 255)
    )

    screen.fill((0, 0, 0))
    screen.blit(welcome_text, welcome_text.get_rect(center=screen.get_rect().center))
    screen.blit(
        instruction_text,
        instruction_text.get_rect(
            center=(screen.get_rect().centerx, screen.get_rect().centery + 60)
        ),
    )
    pygame.display.flip()
    pygame.time.wait(2000)

if __name__ == "__main__":
    run_game()
