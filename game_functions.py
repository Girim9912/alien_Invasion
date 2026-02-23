import sys
import pygame
from bullet import Bullet
from alien import Alien
from time import sleep

def check_keydown_events(event, game_settings, screen, ship, bullets):
    if event.key == pygame.K_RIGHT:
        ship.moving_right=True

    elif event.key ==pygame.K_SPACE:
        #create a bullet and add it to the bullets group
        fire_bullet(game_settings, screen, ship, bullets)

    elif event.key == pygame.K_LEFT:
        ship.moving_left=True
    elif event.key == pygame.K_q:
        sys.exit()

def fire_bullet(game_settings, screen, ship, bullets):
     if len(bullets) < game_settings.bullets_allowed:
            new_bullet=Bullet(game_settings, screen, ship)
            bullets.add(new_bullet)

def check_keyup_events(event, ship):
    if event.key == pygame.K_RIGHT:
        ship.moving_right=False

    elif event.key == pygame.K_LEFT:
        ship.moving_left=False

        
def check_events(game_settings, screen,stats,sb, play_button, ship,aliens, bullets):
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            sys.exit()
        elif e.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y=pygame.mouse.get_pos()
            check_play_button(game_settings, screen, stats,sb, play_button, ship, aliens, bullets, mouse_x,mouse_y)

        elif e.type == pygame.KEYDOWN:
            check_keydown_events(e, game_settings, screen, ship, bullets)
            
        elif e.type == pygame.KEYUP:
            check_keyup_events(e,ship)

def check_play_button(ai_settings, screen, stats,sb, play_button,ship,aliens,bullets, mouse_x, mouse_y):
    
    button_clicked=play_button.rect.collidepoint(mouse_x, mouse_y)
    #new game when click play
    if button_clicked and not stats.game_active:

        # Reset the game settings
        ai_settings.initialize_dynamic_settings()
        
        #hide the mouse
        pygame.mouse.set_visible(False)
        #reset the game stats
        stats.reset_stats()
        stats.game_active=True

        #reset the scoreboard
        sb.prep_score()
        sb.prep_high_score()
        sb.prep_level()
        sb.prep_ships()

        #get rid of any remaining alienns and bullets.
        aliens.empty()
        bullets.empty()

        #create a new fleet and center the ship.abs
        create_fleet(ai_settings, screen, ship, aliens)
        ship.center_ship()

def update_screen(game_settings, screen, stats,sb, ship,aliens, bullets, play_button):
    screen.fill(game_settings.bgl)

  

    #redraw all bullets behind ship and aliens
    for bullet in bullets.sprites():
        bullet.draw_bullet()


    ship.blitme() 
    aliens.draw(screen) 

    #Draw the score infor
    sb.show_score()

    if not stats.game_active:
        play_button.draw_button() 

    #make screen visible   
    pygame.display.flip()
    

def update_bullets(game_settings, screen,stats,sb, ship,aliens, bullets):
     #get rid of bullets     
       
    for bullet in bullets.copy():
            if bullet.rect.bottom <=0:
                bullets.remove(bullet)
    check_bullet_alien_collisions(game_settings,screen,stats,sb, ship, aliens, bullets)
               


def blitme(self):
    #draw ship 
    self.screen.blit(self.img, self.rect)

def create_fleet(game_settings, screen, ship, aliens):
    alien=Alien(game_settings, screen)
    number_aliens_x=get_number_aliens_x(game_settings, alien.rect.width)
    number_rows=get_number_rows(game_settings, ship.rect.height, alien.rect.height)

    #fleet of alies creation

    for row_number in range(number_rows):
        #1st row of aliens
        for alien_number in range(number_aliens_x):
            create_alien(game_settings, screen, aliens, alien_number,row_number)

def get_number_aliens_x(game_settings, alien_width):
    available_space_x=game_settings.sc_width - 2 * alien_width
    number_aliens_x=int(available_space_x / (2 * alien_width))
    return number_aliens_x

def create_alien(game_settings, screen, aliens, alien_number,row_number):

    alien=Alien(game_settings, screen)
    alien_width=alien.rect.width
    alien.x=alien_width + 2 * alien_width * alien_number
    alien.rect.x=alien.x
    alien.rect.y=alien.rect.height +2 * alien.rect.height * row_number
    aliens.add(alien)

def get_number_rows(game_settings, ship_height, alien_height):
    available_space_y=(game_settings.sc_height - ( 3 * alien_height)-ship_height)
    number_rows=int(available_space_y / (2 * alien_height))
    return number_rows

def update_aliens(ai_settings, screen,stats,sb, ship, aliens, bullets):
    #update the position of all aliens in the fleet.
    check_fleet_edges(ai_settings, aliens)
    aliens.update()
    if pygame.sprite.spritecollideany(ship, aliens):
        ship_hit(ai_settings,screen,stats,sb, ship, aliens, bullets)
    check_aliens_bottom(ai_settings, screen, stats,sb,ship, aliens, bullets)


def check_fleet_edges(ai_settings, aliens):
    for alien in aliens.sprites():
        if alien.check_edges():
            change_fleet_direction(ai_settings, aliens)
            break
def change_fleet_direction(ai_settings,aliens):
    for alien in aliens.sprites():
        alien.rect.y +=ai_settings.fleet_drop_speed
    ai_settings.fleet_direction *= -1

def check_bullet_alien_collisions(game_settings, screen,stats,sb, ship, aliens, bullets):
    collisions=pygame.sprite.groupcollide(bullets, aliens, True, True)
    if collisions:
        for aliens in collisions.values():
            stats.score +=game_settings.alien_points * len(aliens)
            sb.prep_score()
        check_high_score(stats,sb)

    if len(aliens)==0:
        #destroy existing bullets and create new fleet and speed up game
        bullets.empty()
        game_settings.increase_speed()
        
        #increase level
        stats.level +=1
        sb.prep_level()

        create_fleet(game_settings,screen, ship, aliens)

def ship_hit(game_settings,screen, stats,sb, ship, aliens, bullets):
    #respond to ship being hit by alien
    #decrement ships_left
    
    if stats.ships_left>0:
        stats.ships_left -=1

        #update scoreboard
        sb.prep_ships()

        #empty the list of aliens and bullets
        aliens.empty()
        bullets.empty()

        #create a new fleet and center the ship.
        create_fleet(game_settings, screen, ship, aliens)
        ship.center_ship()
        
        #sleep
        sleep(1)
    else:
        stats.game_active=False
        pygame.mouse.set_visible(True)

def check_aliens_bottom(game_settings,screen, stats, sb, ship, aliens, bullets):
    screen_rect=screen.get_rect()
    for alien in aliens.sprites():
        if alien.rect.bottom >=screen_rect.bottom:
            #treating as if the ship got hit
            ship_hit(game_settings,screen, stats, sb, ship, aliens, bullets)

def check_high_score(stats, sb):
    #check if there's a new high score
    if stats.score>stats.high_score:
        stats.high_score =stats.score
        sb.prep_high_score()