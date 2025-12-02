


import sys
import pygame
from settings import Settings
from game_stats import GameStats
from ship import Ship
from arsenal import Arsenal
from alien_fleet import AlienFleet

class AlienInvasion:
    def __init__(self):
        pygame.init()
        self.settings = Settings()
        self.game_stats = GameStats(self.settings.starting_ship_count)
        self.screen = pygame.display.set_mode((self.settings.screen_w, self.settings.screen_h))
        pygame.display.set_caption(self.settings.name)

        self.bg = pygame.image.load(str(self.settings.bg_file))
        self.bg = pygame.transform.scale(self.bg, (self.settings.screen_w, self.settings.screen_h))

        pygame.mixer.init()
        self.laser_sound = pygame.mixer.Sound(str(self.settings.laser_sound))
        self.impact_sound = pygame.mixer.Sound(str(self.settings.impact_sound))

        self.ship = Ship(self, Arsenal(self))
        self.alien_fleet = AlienFleet(self)

        self.clock = pygame.time.Clock()
        self.running = True

    def run_game(self):
        while self.running:
            self._check_events()
            self.ship.update()
            self.alien_fleet.update()
            self._check_collisions()
            self._update_screen()
            self.clock.tick(self.settings.FPS)

    def _check_collisions(self):
        if self.ship.check_collisions(self.alien_fleet.fleet) or self.alien_fleet.check_pass_ship():
            self._reset_level()
        collisions = self.alien_fleet.check_collisions(self.ship.arsenal.arsenal)
        if collisions:
            self.impact_sound.play()
        if len(self.alien_fleet.fleet) == 0:
            self._reset_level()

    def _reset_level(self):
        self.game_stats.ships_left -= 1
        if self.game_stats.ships_left <= 0:
            print("GAME OVER")
            pygame.quit()
            sys.exit()

        self.ship._center_ship()
        self.ship.arsenal.arsenal.empty()
        self.alien_fleet.create_fleet()

    def _update_screen(self):
        self.screen.blit(self.bg, (0, 0))
        self.ship.draw()
        self.alien_fleet.draw()
        pygame.display.flip()

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup(event)

    def _check_keydown(self, event):
        if event.key == pygame.K_UP:
            self.ship.moving_up = True
        elif event.key == pygame.K_DOWN:
            self.ship.moving_down = True
        elif event.key == pygame.K_SPACE:
            if self.ship.fire():
                self.laser_sound.play()
        elif event.key == pygame.K_q:
            pygame.quit()
            sys.exit()

    def _check_keyup(self, event):
        if event.key == pygame.K_UP:
            self.ship.moving_up = False
        elif event.key == pygame.K_DOWN:
            self.ship.moving_down = False


if __name__ == "__main__":
    game = AlienInvasion()
    game.run_game()
