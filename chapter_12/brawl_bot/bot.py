import pygame


class Bot:

    def __init__(self, bb_game):

        self.screen = bb_game.screen
        self.screen_rect = bb_game.screen.get_rect()

        self.image = pygame.image.load('chapter_12/brawl_bot/images/brawlbot_trans.bmp')
        self.rect = self.image.get_rect()

        self.rect.center = self.screen_rect.center


    def blitme(self):

        self.screen.blit(self.image, self.rect)
