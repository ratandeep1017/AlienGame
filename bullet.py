import pygame
from pygame.sprite import Sprite
from random import randint


#! A class to manage bullets fired from the ship while Create a bullet object at the ship's current position
class Bullet(Sprite):
    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        # bulletname = f"images//shots//05.png"
        bulletname = f"images//shots//0{(randint(0,9))}.png"
        self.bullet_img = pygame.image.load(bulletname).convert_alpha()
        self.bullet_img = pygame.transform.rotozoom(self.bullet_img, 90, 1)
        self.rect = self.bullet_img.get_rect()
        
        #.to create a rectangle around the bullet object
        # pygame.draw.rect(self.bullet_img, "red", self.rect, 1)
        self.rect.midtop = ai_game.ship.rect.midtop

        # Store the bullet's vertical position as a float.
        self.y = float(self.rect.y)

    #!Move the bullet up the screen
    def update(self):
        # Update the exact position of the bullet.
        self.y -= self.settings.bullet_speed
        # Update the rect position.
        self.rect.y = self.y

    #!Draw the bullet to the screen.
    def draw_bullet(self):
        self.screen.blit(self.bullet_img, self.rect)
