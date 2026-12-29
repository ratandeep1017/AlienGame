import pygame.font


#! A class to build buttons for the game
class Button:
    def __init__(self, ai_game):
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()

        # Set the dimensions and properties of the button.
        self.width, self.height = 220, 30
        self.button_color = "black"
        self.text_color = "green"
        self.font = pygame.font.Font("04B_19.TTF", 50)

        # Build the button's rect object and center it.
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center

        # The button message needs to be prepped only once.
        self._prep_msg()

    #! Turn msg into a rendered image and center text on the button#
    def _prep_msg(self):
        msg = "Press  Space  To  Play"
        #.with black bg
        # self.msg_image = self.font.render(msg, True, self.text_color, self.button_color)
        #.without black bg
        self.msg_image = self.font.render(msg, True, self.text_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    #!Draw blank button and then draw message.
    def draw_button(self):
        # self.screen.fill(self.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)


#    self.font = pygame.font.SysFont(None, 48)
#    high_score_rect = high_score_surface.get_rect(center=(250, 560))

