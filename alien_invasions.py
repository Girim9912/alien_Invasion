import pygame
from settings import Settings as st
from ship import Ship
import game_functions as gf
from pygame.sprite import Group
from alien import Alien
from game_stats import GameStats
from button import Button
from scoreboard import Scoreboard

def run_game():
    pygame.init()
    #initialize game and create a screen object
    game_settings=st()
    screen=pygame.display.set_mode((game_settings.sc_width, game_settings.sc_height))
    # sc=pygame.display.set_mode((1200, 1200))
    pygame.display.set_caption("Invadors")

    #make a play button
    play_button=Button(game_settings, screen, "Play")

    #stats and scoreboard
    stats=GameStats(game_settings)
    sb=Scoreboard(game_settings, screen, stats)
    #set background color.abs
    bgl=game_settings.bgl

    #make a ship
    ship=Ship(game_settings,screen)
    bullets=Group()
    aliens=Group()

    #fleet of aliens
    gf.create_fleet(game_settings, screen,ship, aliens)

    #make an alien
    # alien=Alien(game_settings, screen)

    #start the main loop
    while True:
        gf.check_events(game_settings,screen,stats,sb, play_button, ship,aliens, bullets)
        if stats.game_active:

            ship.update()

            bullets.update()
            gf.update_bullets(game_settings, screen,stats,sb, ship, aliens, bullets)
            gf.update_aliens(game_settings, screen,stats,sb, ship, aliens, bullets)
        gf.update_screen(game_settings, screen, stats, sb, ship, aliens, bullets,play_button)  
run_game()