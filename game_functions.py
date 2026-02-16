import sys
import pygame

def check_keydown_events(event, ship) :
    if event.key == pygame.K_RIGHT:
        ship.moving_right=True

    elif event.key == pygame.K_LEFT:
        ship.moving_left=True

def check_keyup_events(event, ship):
    if event.key == pygame.K_RIGHT:
        ship.moving_right=False

    elif event.key == pygame.K_LEFT:
        ship.moving_left=False

        
def check_events(ship):
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            sys.exit()

        elif e.type == pygame.KEYDOWN:
            check_keydown_events(e,ship)
            

        elif e.type == pygame.KEYUP:
            check_keyup_events(e,ship)






def update_screen(game_settings, screen, ship):
    screen.fill(game_settings.bgl)
    ship.blitme()   
    pygame.display.flip()