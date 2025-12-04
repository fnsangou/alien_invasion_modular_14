class GameStats:
    """Track statistics for the game."""
    def __init__(self, settings):
        self.settings = settings
        self.reset_stats()
        self.max_score = 0  # High score

    def reset_stats(self):
        """Reset stats at start of a new game."""
        self.ships_left = self.settings.starting_ship_count
        self.score = 0
        self.level = 1

    def update_score(self, collisions):
        """Update score after aliens are hit."""
        for aliens in collisions.values():
            self.score += self.settings.alien_points * len(aliens)
        if self.score > self.max_score:
            self.max_score = self.score

    def increase_level(self):
        self.level += 1
