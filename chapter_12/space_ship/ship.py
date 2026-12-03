import pygame


class Ship:
    def __init__(self, ss_game):
        self.screen = ss_game.screen
        self.screen_rect = ss_game.screen.get_rect()

        self.image = pygame.image.load('images/purple_spaceship.bmp')
        self.rect = self.image.get_rect()

        self.rect.midbottom = self.screen_rect.midbottom



    def blitme(self):
        self.screen.blit(self.image, self.rect)
