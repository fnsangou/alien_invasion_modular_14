from pathlib import Path

class Settings:
    """All game settings, static and dynamic."""
    def __init__(self):
        # --- Screen ---
        self.screen_w = 1200
        self.screen_h = 800
        self.FPS = 60
        self.name = "Alien Invasion"
        self.bg_file = Path.cwd() / "Assets/images/Starbasesnow.png"

        # --- Ship ---
        self.ship_w = 60
        self.ship_h = 80
        self.ship_speed = 5
        self.starting_ship_count = 3
        self.ship_file = Path.cwd() / "Assets/images/ship2(no bg).png"

        # --- Bullet ---
        self.bullet_w = 25
        self.bullet_h = 10
        self.bullet_speed = 7
        self.bullet_amount = 5
        self.bullet_file = Path.cwd() / "Assets/images/laserBlast.png"

        # --- Alien ---
        self.alien_w = 60
        self.alien_h = 60
        self.fleet_speed = 1.0
        self.fleet_drop_speed = 20
        self.alien_points = 50
        self.alien_file = Path.cwd() / "Assets/images/ufo_enemy_game_character.png"

        # --- Sounds ---
        self.laser_sound = Path.cwd() / "Assets/sound/laser.mp3"
        self.impact_sound = Path.cwd() / "Assets/sound/impactSound.mp3"

        # --- Play button ---
        self.button_w = 200
        self.button_h = 50
        self.button_color = (0, 135, 50)
        self.text_color = (255, 255, 255)
        self.button_font_size = 48

        # --- Font (Silkscreen chosen) ---
        # Ensure this file exists in your project for the chosen look.
        self.font_file = Path.cwd() / "Fonts/Silkscreen/Silkscreen_Bold.ttf"

        # --- Persistence ---
        self.score_file = Path.cwd() / "score.json"

        # --- Difficulty scaling ---
        self.speedup_scale = 1.1
        self.score_scale = 1.5

        self.initialize_dynamic_settings()

    # Dynamic settings
    def initialize_dynamic_settings(self):
        self.ship_speed = 5
        self.bullet_speed = 7
        self.fleet_speed = 1.0
        self.alien_points = 50

    def increase_speed(self):
        """Increase speed settings and alien points."""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.fleet_speed *= self.speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)
