import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    """A single alien in the fleet."""
    def __init__(self, fleet, x, y):
        super().__init__()
        self.fleet = fleet
        self.game = fleet.game
        self.settings = fleet.settings

        # Load alien image and scale
        self.image = pygame.image.load(str(self.settings.alien_file))
        self.image = pygame.transform.scale(
            self.image, (self.settings.alien_w, self.settings.alien_h)
        )
        self.image = pygame.transform.rotate(self.image, -90)  # face left toward ship

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        # Store decimal positions
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

        # Vertical movement direction: 1 = down, -1 = up
        self.direction = 1

    def update(self):
        """Move alien vertically."""
        self.y += self.settings.fleet_speed * self.direction
        self.rect.y = self.y
        self.x = float(self.rect.x)  # horizontal handled by fleet bounce

    def check_edges(self):
        """Return True if alien hits top or bottom of screen."""
        screen_rect = self.game.screen.get_rect()
        return self.rect.top <= 0 or self.rect.bottom >= screen_rect.bottom

    def draw_alien(self):
        """Draw alien to the screen."""
        self.game.screen.blit(self.image, self.rect)
