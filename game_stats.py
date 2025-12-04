from pathlib import Path
import json

class GameStats:
    """Track statistics for the game and persist high score."""
    def __init__(self, settings):
        self.settings = settings
        self.reset_stats()
        self.max_score = 0
        self._load_high_score()

    def _load_high_score(self):
        path = Path(self.settings.score_file)
        try:
            if path.exists():
                with open(path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.max_score = int(data.get("high_score", 0))
            else:
                self.max_score = 0
        except Exception:
            # corrupt file or read error: reset high score
            self.max_score = 0

    def _save_high_score(self):
        path = Path(self.settings.score_file)
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump({"high_score": int(self.max_score)}, f)
        except Exception:
            # if saving fails, ignore (non-fatal)
            pass

    def reset_stats(self):
        """Reset stats at start of a new game."""
        self.ships_left = self.settings.starting_ship_count
        self.score = 0
        self.level = 1

    def update_score(self, collisions):
        """Update score after aliens are hit; collisions is the dict returned by pygame.groupcollide."""
        for aliens in collisions.values():
            self.score += self.settings.alien_points * len(aliens)
        if self.score > self.max_score:
            self.max_score = self.score
            self._save_high_score()

    def increase_level(self):
        self.level += 1
