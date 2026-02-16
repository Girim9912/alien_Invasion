class Settings():
    """Store all game settings in this class"""
    def __init__(self):
        #game settings
        self.sc_width=1200
        self.sc_height=800
        self.bgl=(230,222,177)
        self.ship_speed_factor=1.5

        #bullet setttings
        self.bullet_speed_factor=3
        self.bullet_width=3
        self.bullet_height=10
        self.bullet_color=60,60,60
