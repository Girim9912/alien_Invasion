import sys
import pygame
from pygame.sprite import Sprite

class Ship(Sprite):
    def __init__(self,game_settings, screen):

        #initilize the ship and set its starting positon.
        super(Ship,self).__init__()
        self.screen=screen

        self.game_settings=game_settings

        #load image
        self.image=pygame.image.load('images/alien.bmp')
        self.rect=self.image.get_rect()
        self.screen_rect=screen.get_rect()

        self.rect.centerx=self.screen_rect.centerx
        self.rect.bottom=self.screen_rect.bottom

        self.center=float(self.rect.centerx)

        #movement flag
        self.moving_right=False
        self.moving_left=False

    def update(self):
        #update ship's position based on movement flag
        #updare the ship's center value, not the rect
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.center += self.game_settings.ship_speed_factor
        if self.moving_left and self.rect.left > 0:
           self.center -= self.game_settings.ship_speed_factor

        #update rect object from self.center
        self.rect.centerx=self.center

    def blitme(self):
        #draw ship 
        self.screen.blit(self.image, self.rect)

    def center_ship(self):
        self.center=self.screen_rect.centerx
        