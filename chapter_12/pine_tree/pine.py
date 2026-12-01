import pygame


class Pine:

    def __init__(self, pt_game):

        self.screen = pt_game.screen
        self.screen_rect = pt_game.screen.get_rect()

        self.image = pygame.image.load('images/pinetree.bmp')
        self.rect = self.image.get_rect()

        self.rect.midbottom = self.screen_rect.midbottom

    def blitme(self):

        self.screen.blit(self.image, self.rect)
