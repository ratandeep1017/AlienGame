import pygame, random
from pygame.sprite import Sprite


#! A class to manage the ship
class Ship(Sprite):
    #!Initialize ship + set its starting position.
    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()
        self.settings = ai_game.settings

        # shipName = f"images\ships\s11.png"
        shipName = f"images/ships/s{random.choice([11,22,33,44,55])}.png"
        self.image = pygame.image.load(shipName).convert_alpha()
        self.image = pygame.transform.scale(self.image, (130, 130))
        self.rect = self.image.get_rect()  # center=(550, 600)
        # pygame.draw.rect(self.image, "red", self.rect, 1)

        self.lifeline = pygame.image.load(f"images//1.png").convert_alpha()
        self.lifeline = pygame.transform.scale(self.lifeline, (130, 130))
        self.lifeline_rect = self.lifeline.get_rect()  # center=(550, 600)

        # Start each new ship at the bottom center of the screen.
        self.rect.midbottom = self.screen_rect.midbottom

        # Store a float for the ship's exact horizontal position.
        self.x = float(self.rect.x)  # 475.0

        # Movement flag; start with a ship that's not moving.
        self.moving_right = self.moving_left = False

    #!Update the ship's position based on the movement flag.
    def update(self):
        # Update the ship's x value, not the rect.
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed

        # Update rect object from self.x.
        self.rect.x = self.x

    #!Draw the ship at its current location.
    def blitme(self):
        self.screen.blit(self.image, self.rect)

    #!Center the ship on the screen
    def center_ship(self):
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)
