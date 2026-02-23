class Settings():
    """Store all game settings in this class"""
    def __init__(self):
        #game settings
        self.sc_width=1200
        self.sc_height=800
        self.bgl=(230,230,230)
        
        #bullet setttings
        self.bullet_speed_factor=2
        self.bullet_width=300
        self.bullet_height=10
        self.bullet_color=60,60,60
        self.bullets_allowed=3

        #alien settings
        self.alien_speed_factor=1
        self.fleet_drop_speed=10
        self.fleet_direction=1

        #ship configurations
        self.ship_speed_factor=1.5
        self.ship_limit=3

        #how quickly the game speeds up
        self.speedup_scale=1.1
        #how quickly the alien point values increase
        self.score_scale=1.5

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        #initialize settings that change throughout the game
        self.ship_speed_factor=1.5
        self.bullet_speed_factor=3
        self.alien_speed_factor=1
        self.fleet_direction=1
        self.alien_points=50

    def increase_speed(self):
        self.ship_speed_factor *=self.speedup_scale
        self.bullet_speed_factor=self.bullet_speed_factor * self.speedup_scale
        self.alien_speed_factor *=self.speedup_scale

        self.alien_points=int(self.alien_points* self.score_scale)
        print(self.alien_points)



