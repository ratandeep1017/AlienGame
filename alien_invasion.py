import sys, pygame, random
from time import sleep
from settings import Settings
from alien import Alien
from ship import Ship
from game_stats import GameStats
from bullet import Bullet
from button import Button
from scoreboard import Scoreboard


#!Overall class to manage game assets and behavior
class AlienInvasion:
    def __init__(self):
        pygame.mixer.pre_init()
        # pygame.mixer.init()

        pygame.init()
        bgm = pygame.mixer.Sound("sound//bgm.wav")
        bgm.set_volume(0.5)
        bgm.play(loops=-1)
        self.clock = pygame.time.Clock()

        # . Start Alien Invasion in an active state.
        self.game_active = False

        # .Create a settings object
        self.settings = Settings()
        width, height = self.settings.screen_width, self.settings.screen_height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Alien Invasion")

        # . Make the Play button.
        self.play_button = Button(self)

        # .Create an instance to store game statistics.
        self.stats = GameStats(self)

        # . Create an instance to store game statistics, and create a scoreboard.
        self.sb = Scoreboard(self)

        # .Create a Ship instance
        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self._create_fleet()

        # .CREATE A BACKGROUND SURFACE
        bgName = f"images//bg//{random.choice([1, 3, 4])}.png"
        # bgName = f"images//bg//4.png"
        self.bg_surface = pygame.image.load(bgName).convert_alpha()
        self.bg_surface = pygame.transform.scale(self.bg_surface, (width, height))

        # . import sounds
        self.shot = pygame.mixer.Sound("sound//shot.mp3")
        self.boom = pygame.mixer.Sound("sound//explosion2.wav")
        self.levelUp = pygame.mixer.Sound("sound//get_supplies.wav")
        # self.boom.play()
        # self.levelUp.play()

    #! EVENT LOOP
    def run_game(self):
        while True:
            self._check_events()
            if self.game_active:
                self._update_aliens()
                self.ship.update()
                self._update_bullets()
            self._update_screen()
            self.clock.tick(60)

    #!=====================================================
    # .================== FUNCTIONS =======================
    #!=====================================================

    #!Respond to keypresses and mouse events.
    def _check_events(self):
        for event in pygame.event.get():
            # .exit the pygame code
            if event.type == pygame.QUIT:
                self.QUIT()

            # .Move the ship to the right.
            if event.type == pygame.KEYDOWN:
                if not self.game_active:
                    self._check_play_button(event)
                    if event.key == pygame.K_q:
                        self.QUIT()
                else:
                    self._check_keydown_events(event)

                # self.check_screen_size(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            # elif event.type == pygame.MOUSEBUTTONDOWN:
            #     mouse_pos = pygame.mouse.get_pos()

    #!Start a new game when the player clicks Play.
    def _check_play_button(self, event):
        if event.key == pygame.K_SPACE and not self.game_active:
            self.settings.initialize_dynamic_settings()
            self.stats.reset_stats()
            self.sb.prep_score()
            self.sb.prep_level()
            self.sb.prep_ships()
            self.game_active = True
            # Get rid of any remaining bullets and aliens.
            self.bullets.empty()
            self.aliens.empty()
            # Create a new fleet and center the ship.
            self._create_fleet()
            self.ship.center_ship()

    #!Min or Max screen size
    def check_screen_size(self, event):
        if event.key == pygame.K_f:
            self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
            self.settings.screen_width = self.screen.get_rect().width
            self.settings.screen_height = self.screen.get_rect().height

    #!Respond to keypresses.
    def _check_keydown_events(self, event):
        # .MOVE RIGHT
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        # .MOVE LEFT
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        # .EXIT BY PRESING (q)
        elif event.key == pygame.K_q:
            self.QUIT()
        # .FIRE BULLET
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()

    def QUIT(self):
        pygame.quit()
        sys.exit()

    #!Respond to key releases.
    def _check_keyup_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    #!reate a new bullet and add it to the bullets group
    def _fire_bullet(self):
        if len(self.bullets) < self.settings.bullets_allowed:
            self.shot.play()
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    def _update_bullets(self):
        """Update bullet positions, remove off-screen bullets, and check collisions."""
        self.bullets.update()

        # .Get rid of bullets that have disappeared.
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

        # . function call to check for collission
        self._check_bullet_alien_collisions()

    #!Respond to bullet-alien collisions.
    def _check_bullet_alien_collisions(self):
        # .Check for any bullets that have hit aliens. If so, get rid of the bullet and the alien.
        collisions = pygame.sprite.groupcollide(self.aliens, self.bullets, True, True)

        if not self.aliens:  # Destroy existing bullets and create new fleet.
            self.bullets.empty()
            self._create_fleet()
            self.settings.increase_speed()

            # Increase level.
            self.stats.level += 1
            self.levelUp.play()
            self.sb.prep_level()
        if collisions:
            for aliens in collisions.values():
                self.stats.score += self.settings.alien_points * len(aliens)

            self.sb.prep_score()
            self.sb.check_high_score()
        # The add() and remove() method is similar to append() and pop(), but it’s written specifically for Pygame groups. and The bullets.sprites() method returns a list of all sprites in the group bullets
        # The two True arguments tell Pygame to delete the bullets and aliens that have collided.

    #!Respond to the ship being hit by an alien
    def _ship_hit(self):
        self.stats.ships_left -= 1
        self.sb.prep_ships()
        if self.stats.ships_left > 0:
            # Get rid of any remaining bullets and aliens.
            self.bullets.empty()
            self.aliens.empty()
            # Create a new fleet and center the ship.
            self._create_fleet()
            self.ship.center_ship()
            # Pause.
            self.boom.play()
            sleep(0.5)
        else:
            self.boom.play()
            self.game_active = False
            # self.QUIT()

    #! .Check if any aliens have reached the bottom of the screen.
    def _check_aliens_bottom(self):
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                # Treat this the same as if the ship got hit.
                self._ship_hit()
                break

    #!Create the fleet of aliens.
    def _create_fleet(self):
        # Create an alien and keep adding aliens until there's no room left.
        # Spacing between aliens is one alien width and one alien height.
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        current_x, current_y = alien_width, alien_height
        while current_y < (self.settings.screen_height - 3 * alien_height):
            while current_x < (self.settings.screen_width - 1 * alien_width):
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_width
            # Finished a row; reset x value, and increment y value.
            current_x = alien_width
            current_y += 2 * alien_height

    # .Create an alien and place it in the row
    def _create_alien(self, x_position, y_position):
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    #!Update the positions of all aliens in the fleet.
    def _update_aliens(self):
        self._check_fleet_edges()
        self.aliens.update()
        # Look for alien-ship collisions.
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
        # Look for aliens hitting the bottom of the screen.
        self._check_aliens_bottom()

    #!Respond appropriately if any aliens have reached an edge.
    def _check_fleet_edges(self):
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    #!Drop the entire fleet and change the fleet's direction
    def _change_fleet_direction(self):
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    #!Create a single alien
    # def _create_fleet(self):
    #     alien = Alien(self)
    #     self.aliens.add(alien)
    #     print(alien)

    #!Update images on the screen, and flip to the new screen
    def _update_screen(self):
        self.screen.blit(self.bg_surface, (0, 0))
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.aliens.draw(self.screen)
        self.ship.blitme()
        self.sb.show_score()

        # Draw the play button if the game is inactive.
        if not self.game_active:
            self.play_button.draw_button()

        pygame.display.flip()


if __name__ == "__main__":
    #!Make a game instance, and run the game.

    ai = AlienInvasion()
    ai.run_game()
