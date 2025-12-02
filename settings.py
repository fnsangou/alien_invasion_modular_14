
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
        self.fleet_direction = 1  # vertical direction (1 = down, -1 = up)
        #self.alien_file = Path.cwd() /  C:\Users\Floriane Nsangou\Desktop\alien_invasion_modular\Assets\images\ufo_alien_enemy_game_charcacter
        #self.alien_file = Path(r"C:\Users\Floriane Nsangou\Desktop\alien_invasion_modular\Assets\images\ufo_alien_enemy_game_charcacter.png")
        self.alien_file = Path.cwd() / "Assets/images/ufo_enemy_game_character.png"



        # Background
        self.bg_file = Path.cwd() / "Assets/images/Starbasesnow.png"

        # Sounds
        self.laser_sound = Path.cwd() / "Assets/sound/laser.mp3"
        self.impact_sound = Path.cwd() / "Assets/sound/impactSound.mp3"
