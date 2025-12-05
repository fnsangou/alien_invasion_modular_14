import pygame
from pygame.sprite import Group, Sprite

class ShipIcon(Sprite):
    """Small ship image to show remaining lives."""
    def __init__(self, screen, image, x, y):
        super().__init__()
        self.screen = screen
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def draw(self):
        self.screen.blit(self.image, self.rect)


class Scoreboard:
    """Displays score, high score, level, and lives as ships."""
    def __init__(self, screen, stats, ship_image):
        self.screen = screen
        self.stats = stats
        self.ship_image = pygame.transform.scale(ship_image, (40, 40))  # small icon
        self.text_color = (255, 255, 255)
        self.font = pygame.font.Font(None, 48)

        self.prep_score()
        self.prep_high_score()
        self.prep_level()
        self.prep_ships()

    def prep_score(self):
        """Render the current score."""
        score_str = f"Score: {self.stats.score}"
        self.score_image = self.font.render(score_str, True, self.text_color)

    def prep_high_score(self):
        """Render the high score."""
        high_score_str = f"High: {self.stats.max_score}"
        self.high_score_image = self.font.render(high_score_str, True, self.text_color)

    def prep_level(self):
        """Render the current level."""
        level_str = f"Level: {self.stats.level}"
        self.level_image = self.font.render(level_str, True, self.text_color)

    def prep_ships(self):
        """Create a group of ship icons for remaining lives."""
        self.ships = Group()
        for ship_number in range(self.stats.ships_left):
            x = 10 + ship_number * (self.ship_image.get_width() + 10)
            y = 10
            ship = ShipIcon(self.screen, self.ship_image, x, y)
            self.ships.add(ship)

    def draw(self):
        """Draw score, high score, level, and remaining lives."""
        # Score top-right
        self.screen.blit(self.score_image, (self.screen.get_width() - self.score_image.get_width() - 20, 10))
        # High score top-center
        self.screen.blit(self.high_score_image, ((self.screen.get_width() - self.high_score_image.get_width()) // 2, 10))
        # Level below score
        self.screen.blit(self.level_image, (self.screen.get_width() - self.level_image.get_width() - 20, 60))
        # Draw ships
        for ship in self.ships:
            ship.draw()
