import pygame.font
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
class Hud:
    def __init__(self, ai_game: "AlienInvasion"):
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.game_stats

        # Load font (fallback if missing)
        try:
            self.font = pygame.font.Font(str(self.settings.font_file), self.settings.hud_font_size)
        except:
            self.font = pygame.font.SysFont(None, self.settings.hud_font_size)

        # Prepare initial score images
        self._prep_score()
        self._prep_high_score()
        self._prep_level()
        self._prep_ships()

    def _prep_score(self):
        rounded_score = round(self.stats.score, -1)
        score_str = f"Score: {rounded_score:,}"
        self.score_image = self.font.render(score_str, True, self.settings.text_color)
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20

    def _prep_high_score(self):
        high_score = round(self.stats.max_score, -1)
        high_score_str = f"High Score: {high_score:,}"
        self.high_score_image = self.font.render(high_score_str, True, self.settings.text_color)
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen_rect.centerx
        self.high_score_rect.top = 20

    def _prep_level(self):
        level_str = f"Level: {self.stats.level}"
        self.level_image = self.font.render(level_str, True, self.settings.text_color)
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.screen_rect.right - 20
        self.level_rect.top = self.score_rect.bottom + 10

    def _prep_ships(self):
        ships_str = f"Ships Left: {self.stats.ships_left}"
        self.ships_image = self.font.render(ships_str, True, self.settings.text_color)
        self.ships_rect = self.ships_image.get_rect()
        self.ships_rect.left = 20
        self.ships_rect.top = 20

    def draw(self):
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self