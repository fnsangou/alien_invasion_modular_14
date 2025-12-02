import pygame
from bullet import Bullet

class Arsenal:
    def __init__(self, game):
        self.game = game
        self.settings = game.settings
        self.arsenal = pygame.sprite.Group()

    def update_arsenal(self):
        self.arsenal.update()
        for bullet in self.arsenal.copy():
            if bullet.rect.left > self.game.settings.screen_w:
                self.arsenal.remove(bullet)

    def draw(self):
        for bullet in self.arsenal:
            bullet.draw_bullet()

    def fire_bullet(self):
        if len(self.arsenal) < self.settings.bullet_amount:
            bullet = Bullet(self.game)
            self.arsenal.add(bullet)
            return True
        return False
