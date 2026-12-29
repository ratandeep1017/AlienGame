import pygame, random
from pygame.sprite import Sprite


class Alien(Sprite):
    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        alienShip = f"images//ships//ufo{random.choice([11, 33])}.png"
        # alienShip = f"images//ships//ufo11.png"
        self.image = pygame.image.load(alienShip).convert_alpha()
        self.image = pygame.transform.scale(self.image, (70, 70))
        self.rect = self.image.get_rect()

        # .to create a rectangle around the alien object
        # pygame.draw.rect(self.image, "red", self.rect, 1)

        # self.rect.x , self.rect.y = 50,20
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        self.x = float(self.rect.x)

    #!Move the alien right or left
    def update(self):
        # self.x += self.settings.alien_speed
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x

    #!Return True if alien is at edge of screen.
    def check_edges(self):
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)
