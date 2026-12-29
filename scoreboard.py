# import pygame.font
# from pygame.sprite import Group
# from ship import Ship


# #! A class to report scoring information
# class Scoreboard:
#     # Initialize scorekeeping attributes
#     def __init__(self, ai_game):
#         self.ai_game = ai_game
#         self.screen = ai_game.screen


#         self.screen_rect = self.screen.get_rect()
#         self.settings = ai_game.settings
#         self.stats = ai_game.stats
#         # Font settings for scoring information.
#         self.text_color = "white"
#         self.bg_color = "black"
#         self.font = pygame.font.Font("04B_19.TTF", 40)

#         # Prepare the initial score image.
#         self.prep_score()
#         self.prep_high_score()
#         self.prep_level()
#         self.prep_ships()

#     #!Show how many ships are left.
#     def prep_ships(self):
#         self.ships = Group()
#         for ship_number in range(self.stats.ships_left):
#             ship = Ship(self.ai_game)
#             ship.rect.x = 10 + ship_number * ship.rect.width
#             ship.rect.y = 10
#             self.ships.add(ship)

#     #! Turn the score into a rendered image
#     def prep_score(self):
#         rounded_score = round(self.stats.score, -1)
#         score_str = f"Score: {rounded_score:,}"
#         self.score_image = self.font.render(score_str, True, self.text_color)
#         # self.score_image = self.font.render(score_str, True, self.text_color, self.bg_color)

#         # Display the score at the top right of the screen.
#         self.score_rect = self.score_image.get_rect()
#         self.score_rect.right = self.screen_rect.right - 20
#         self.score_rect.top = 50

#     #!Turn the high score into a rendered image.
#     def prep_high_score(self):
#         high_score = round(self.stats.high_score, -1)
#         high_score_str = f"High Score: {high_score:,}"
#         self.high_score_image = self.font.render(high_score_str, True, self.text_color)

#         # Center the high score at the top of the screen.
#         self.high_score_rect = self.high_score_image.get_rect()
#         # self.high_score_rect.left = self.high_score_rect.left + 20
#         # self.high_score_rect.top = self.score_rect.top
#         self.high_score_rect.right = self.screen_rect.right - 20
#         self.high_score_rect.top = 10

#     #!Check to see if there's a new high score.
#     def check_high_score(self):
#         if self.stats.score > self.stats.high_score:
#             self.stats.high_score = self.stats.score
#             self.prep_high_score()

#     #!Turn the level into a rendered image
#     def prep_level(self):
#         level_str = f"Level: {str(self.stats.level)}"
#         self.level_image = self.font.render(level_str, True, self.text_color)

#         # Position the level below the score.
#         self.level_rect = self.level_image.get_rect()
#         self.level_rect.centerx = self.screen_rect.centerx
#         self.level_rect.top = self.score_rect.top

#     #! Draw score to the screen
#     def show_score(self):
#         self.screen.blit(self.score_image, self.score_rect)
#         self.screen.blit(self.high_score_image, self.high_score_rect)
#         self.screen.blit(self.level_image, self.level_rect)
#         # self.ships.draw(self.screen)
#         self.ships.draw(self.screen)


import pygame.font
from pygame.sprite import Group
from ship import Ship


#! A class to report scoring information
class Scoreboard:
    # Initialize scorekeeping attributes
    def __init__(self, ai_game):
        self.ai_game = ai_game
        self.screen = ai_game.screen

        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.stats
        # Font settings for scoring information.
        self.text_color = "white"
        self.bg_color = "black"
        self.font = pygame.font.Font("04B_19.TTF", 40)

        self.lifeline = pygame.image.load("images//1.png").convert_alpha()
        self.lifeline = pygame.transform.scale(self.lifeline, (50, 50))
        self.lifeline_rect = self.lifeline.get_rect()

        # Prepare the initial score image.
        self.prep_high_score()
        self.prep_score()
        self.prep_level()
        self.prep_ships()

    #!Show how many ships are left.
    def prep_ships(self):
        self.lives = Group()
        for ship_number in range(self.stats.ships_left):
            lifeline = pygame.sprite.Sprite()  # Create a sprite object
            lifeline.image = self.lifeline.copy()  # Create a copy of the lifeline image
            lifeline.rect = lifeline.image.get_rect()
            lifeline.rect.x = 10 + ship_number * lifeline.rect.width
            lifeline.rect.y = 10
            self.lives.add(lifeline)

    #! Turn the score into a rendered image
    def prep_score(self):
        rounded_score = round(self.stats.score, -1)
        score_str = f"Score: {rounded_score:,}"
        self.score_image = self.font.render(score_str, True, self.text_color)

        # Display the score at the top right of the screen.
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 50

    #!Turn the high score into a rendered image.
    def prep_high_score(self):
        high_score = round(self.stats.high_score, -1)
        high_score_str = f"High Score: {high_score:,}"
        self.high_score_image = self.font.render(high_score_str, True, self.text_color)

        # Center the high score at the top of the screen.
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.right = self.screen_rect.right - 20
        self.high_score_rect.top = 10

    #!Check to see if there's a new high score.
    def check_high_score(self):
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            self.prep_high_score()

    #!Turn the level into a rendered image
    def prep_level(self):
        level_str = f"Level: {str(self.stats.level)}"
        self.level_image = self.font.render(level_str, True, self.text_color)

        # Position the level below the score.
        self.level_rect = self.level_image.get_rect()
        self.level_rect.centerx = self.screen_rect.centerx
        self.level_rect.top = 20

    #! Draw score to the screen
    def show_score(self):
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        # self.ships.draw(self.screen)
        self.lives.draw(self.screen)
