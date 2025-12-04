
import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    def __init__(self, fleet, x, y):
        super().__init__()
        self.fleet = fleet
        self.game = fleet.game
        self.settings = fleet.settings

        self.image = pygame.image.load(str(self.settings.alien_file))
        self.image = pygame.transform.scale(self.image, (self.settings.alien_w, self.settings.alien_h))
        self.image = pygame.transform.rotate(self.image, -90)  # face left toward ship

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

        self.direction = 1  # vertical movement: 1=down, -1=up

    def update(self):
        self.y += self.settings.fleet_speed * self.direction
        self.rect.y = self.y
        self.x = float(self.rect.x)

    def check_edges(self):
        screen_rect = self.game.screen.get_rect()
        return self.rect.top <= 0 or self.rect.bottom >= screen_rect.bottom

    def draw_alien(self):
        self.game.screen.blit(self.image, self.rect)
