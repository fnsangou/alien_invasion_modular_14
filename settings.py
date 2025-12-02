
from pathlib import Path

class Settings:
    def __init__(self):
        # Screen
        self.screen_w = 1200
        self.screen_h = 800
        self.FPS = 60
        self.name = "Alien Invasion"

        # Ship
        self.ship_w = 60
        self.ship_h = 80
        self.ship_speed = 5
        self.starting_ship_count = 3
        self.ship_file = Path.cwd() / "Assets/images/ship2(no bg).png"

        # Bullet
        self.bullet_w = 25
        self.bullet_h = 10
        self.bullet_speed = 7
        self.bullet_amount = 5
        self.bullet_file = Path.cwd() / "Assets/images/laserBlast.png"

        # Alien
        self.alien_w = 60
        self.alien_h = 60
        self.alien_speed = 1.0
        self.fleet_drop_speed = 20
        self.fleet_direction = 1  
        self.alien_file = Path.cwd() / "Assets/images/ufo_enemy_game_character.png"

        # Background
        self.bg_file = Path.cwd() / "Assets/images/Starbasesnow.png"

        # Sounds
        self.laser_sound = Path.cwd() / "Assets/sound/laser.mp3"
        self.impact_sound = Path.cwd() / "Assets/sound/impactSound.mp3"

        # Play Button
        self.button_w = 200
        self.button_h = 50
        self.button_color = (0, 135, 50)
        self.text_color = (255, 255, 255)
        self.button_font_size = 48

        # Font
        self.font_file = Path.cwd() / "Fonts" / "Silkscreen" / "Silkscreen_Bold.ttf"
