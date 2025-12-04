import pygame
from pathlib import Path

class Scoreboard:
    """Draw HUD: top-left score + level, top-center high score (HUD style B)."""

    def __init__(self, game):
        self.game = game
        self.screen = game.screen
        self.settings = game.settings
        self.stats = game.game_stats

        # Font: try Silkscreen (user choice A); fallback to default if missing
        try:
            font_path = Path(self.settings.font_file)
            if font_path.exists():
                self.font = pygame.font.Font(str(font_path), 28)
            else:
                raise FileNotFoundError
        except Exception:
            self.font = pygame.font.SysFont(None, 28)

        self.color = (255, 255, 255)  # white

    def _render_text(self, text):
        return self.font.render(text, True, self.color)

    def draw(self):
        # Score (top-left)
        score_surf = self._render_text(f"Score: {self.stats.score}")
        self.screen.blit(score_surf, (20, 12))

        # Level below score
        level_surf = self._render_text(f"Level: {self.stats.level}")
        self.screen.blit(level_surf, (20, 12 + score_surf.get_height() + 6))

        # Ships left below level
        ships_surf = self._render_text(f"Ships: {self.stats.ships_left}")
        self.screen.blit(ships_surf, (20, 12 + score_surf.get_height() + level_surf.get_height() + 12))

        # High score centered at top
        high_text = f"High Score: {self.stats.max_score}"
        high_surf = self._render_text(high_text)
        screen_w = self.settings.screen_w
        high_x = (screen_w - high_surf.get_width()) // 2
        self.screen.blit(high_surf, (high_x, 12))
