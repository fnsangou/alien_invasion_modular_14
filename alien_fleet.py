

import pygame
from alien import Alien

class AlienFleet:
    def __init__(self, game):
        self.game = game
        self.settings = game.settings
        self.fleet = pygame.sprite.Group()
        self.fleet_drop_speed = self.settings.fleet_drop_speed
        self.create_fleet()

    def create_fleet(self):
        """Create a fleet of aliens in 4 columns vertically across the screen height."""
        self.fleet.empty()
        alien_w = self.settings.alien_w
        alien_h = self.settings.alien_h
        screen_h = self.settings.screen_h

        aliens_per_column = screen_h // (alien_h + 10)
        num_columns = 4  # 4 columns of aliens

        for col in range(num_columns):
            for row in range(aliens_per_column):
                x = self.settings.screen_w - (alien_w + 10) * (col + 1)
                y = row * (alien_h + 10)
                alien = Alien(self, x, y)
                self.fleet.add(alien)

    def update(self):
        """Update all aliens and handle vertical bouncing."""
        edge_hit = False
        for alien in self.fleet.sprites():
            alien.update()
            if alien.check_edges():  # bounce off top/bottom
                edge_hit = True

        if edge_hit:
            self._bounce_fleet()

    def _bounce_fleet(self):
        """Reverse vertical direction and move fleet one step left toward ship."""
        for alien in self.fleet.sprites():
            alien.direction *= -1  # reverse vertical movement
            alien.rect.x -= self.fleet_drop_speed
            alien.x = float(alien.rect.x)

    def draw(self):
        for alien in self.fleet:
            alien.draw_alien()

    def check_collisions(self, group):
        """Return dict of collisions with bullets."""
        return pygame.sprite.groupcollide(self.fleet, group, True, True)

    def check_pass_ship(self):
        """Return True if any alien reaches the ship's x position."""
        for alien in self.fleet:
            if alien.rect.left <= self.game.ship.rect.right:
                return True
        return False
