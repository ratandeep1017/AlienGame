# .A class to store all settings for Alien Invasion.
class Settings:
    def __init__(self):
        self.screen_width, self.screen_height = 1000, 700
        # self.bullet_width, self.bullet_height = 127, 123

        self.ship_limit = 3
        self.bullets_allowed = 10
        self.fleet_drop_speed = 10.0
        self.speedup_scale = 1.5
        self.score_scale = 1.5
        self.initialize_dynamic_settings()

    #!Initialize settings that change throughout the game
    def initialize_dynamic_settings(self):
        # Alien settings
        self.ship_speed = 4.0
        self.bullet_speed = 3.0
        self.alien_speed = 2.0
        self.fleet_direction = 1  # 1 represents right; -1 represents left.
        self.alien_points = 10  # Scoring settings

    #!Increase speed settings.
    def increase_speed(self):
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)
        # print(self.alien_points) # new points for updated alienships
