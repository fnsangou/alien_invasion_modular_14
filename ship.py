import pygame
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    from arsenal import Arsenal

class Ship(pygame.sprite.Sprite):
    def __init__(self, game: "AlienInvasion", arsenal: "Arsenal"):
        super().__init__()
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.arsenal = arsenal
        self.boundaries = self.screen.get_rect()

        # Load and scale ship image
        self.image = pygame.image.load(str(self.settings.ship_file))
        self.image = pygame.transform.scale(
            self.image, (self.settings.ship_w, self.settings.ship_h)
        )
        self.image = pygame.transform.rotate(self.image, -90)  # face left

        self.rect = self.image.get_rect()
        self._center_ship()

        # Movement flags
        self.moving_up = False
        self.moving_down = False

    def _center_ship(self):
        """Center the ship on the left middle of the screen."""
        self.rect.midleft = self.boundaries.midleft
        self.y = float(self.rect.y)

    def update(self):
        """Update ship position and arsenal bullets."""
        if self.moving_up and self.rect.top > 0:
            self.y -= self.settings.ship_speed
        if self.moving_down and self.rect.bottom < self.boundaries.bottom:
            self.y += self.settings.ship_speed
        self.rect.y = self.y
        self.arsenal.update_arsenal()

    def draw(self):
        """Draw ship and bullets."""
        self.arsenal.draw()
        self.screen.blit(self.image, self.rect)

    def fire(self):
        """Fire a bullet from the ship."""
        return self.arsenal.fire_bullet()

    def check_collisions(self, group):
        """Check if ship collides with any sprite in the group."""
        if pygame.sprite.spritecollideany(self, group):
            self._center_ship()
            return True
        return False
