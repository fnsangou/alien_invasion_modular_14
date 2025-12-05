import sys
import pygame
from settings import Settings
from game_stats import GameStats
from ship import Ship
from arsenal import Arsenal
from alien_fleet import AlienFleet
from button import Button
from scoreboard import Scoreboard  # HUD/score display

class AlienInvasion:
    """Main game class."""
    def __init__(self):
        pygame.init()
        self.settings = Settings()
        self.settings.initialize_dynamic_settings()

        # Game stats
        self.game_stats = GameStats(self.settings)

        # Screen
        self.screen = pygame.display.set_mode(
            (self.settings.screen_w, self.settings.screen_h)
        )
        pygame.display.set_caption(self.settings.name)

        # Background
        try:
            self.bg = pygame.image.load(str(self.settings.bg_file))
            self.bg = pygame.transform.scale(
                self.bg, (self.settings.screen_w, self.settings.screen_h)
            )
        except FileNotFoundError:
            self.bg = pygame.Surface((self.settings.screen_w, self.settings.screen_h))
            self.bg.fill((0, 0, 0))

        # Sounds
        pygame.mixer.init()
        self.laser_sound = pygame.mixer.Sound(str(self.settings.laser_sound))
        self.impact_sound = pygame.mixer.Sound(str(self.settings.impact_sound))

        # Game objects
        self.ship = Ship(self)  # Ship initializes its own arsenal
        self.arsenal = self.ship.arsenal  # Shortcut to arsenal
        self.alien_fleet = AlienFleet(self)
        self.play_button = Button(self, "Play")

        # Scoreboard / HUD
        self.scoreboard = Scoreboard(
            screen=self.screen,
            stats=self.game_stats,
            ship_image=self.ship.image
        )

        # Clock & game state
        self.clock = pygame.time.Clock()
        self.game_active = False

    def run_game(self):
        """Main loop of the game."""
        while True:
            self._check_events()
            if self.game_active:
                self.ship.update()
                self.arsenal.update_arsenal()
                self.alien_fleet.update()
                self._check_collisions()
            self._update_screen()
            self.clock.tick(self.settings.FPS)

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if not self.game_active and self.play_button.check_clicked(
                    pygame.mouse.get_pos()
                ):
                    self._start_game()

            elif event.type == pygame.KEYDOWN and self.game_active:
                if event.key == pygame.K_UP:
                    self.ship.moving_up = True
                elif event.key == pygame.K_DOWN:
                    self.ship.moving_down = True
                elif event.key == pygame.K_SPACE and self.ship.fire():
                    self.laser_sound.play()
                elif event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

            elif event.type == pygame.KEYUP and self.game_active:
                if event.key == pygame.K_UP:
                    self.ship.moving_up = False
                elif event.key == pygame.K_DOWN:
                    self.ship.moving_down = False

    def _start_game(self):
        """Initialize/reset everything when starting a new game."""
        self.game_stats.reset_stats()
        self.settings.initialize_dynamic_settings()
        self.arsenal.arsenal.empty()
        self.alien_fleet.create_fleet()
        self.ship._center_ship()
        self.game_active = True
        pygame.mouse.set_visible(False)

    def _check_collisions(self):
        # Ship hit or alien reaches left edge
        if self.ship.check_collisions(self.alien_fleet.fleet) or self.alien_fleet.check_fleet_bottom():
            self._reset_level()

        # Bullet collisions with aliens
        collisions = self.alien_fleet.check_collisions(self.arsenal.arsenal)
        if collisions:
            self.impact_sound.play()
            self.game_stats.update_score(collisions)
            self.scoreboard.prep_score()  # Update HUD

        # All aliens destroyed → next level
        if len(self.alien_fleet.fleet) == 0:
            self._new_level()

    def _reset_level(self):
        """Reset positions and ships after hit."""
        self.game_stats.ships_left -= 1
        self.scoreboard.prep_ships()  # Update lives display
        if self.game_stats.ships_left <= 0:
            self.game_active = False
            pygame.mouse.set_visible(True)
            return

        self.ship._center_ship()
        self.arsenal.arsenal.empty()
        self.alien_fleet.create_fleet()

    def _new_level(self):
        """Clear bullets, create new aliens, increase speed & level."""
        self.arsenal.arsenal.empty()
        self.alien_fleet.create_fleet()
        self.settings.increase_speed()
        self.game_stats.increase_level()
        self.scoreboard.prep_level()
        self.ship._center_ship()

    def _update_screen(self):
        """Draw everything to the screen."""
        self.screen.blit(self.bg, (0, 0))
        self.ship.draw()
        self.arsenal.draw()
        self.alien_fleet.draw()
        self.scoreboard.draw()  # Draw HUD
        if not self.game_active:
            self.play_button.draw_button()
        pygame.display.flip()


if __name__ == "__main__":
    game = AlienInvasion()
    game.run_game()
