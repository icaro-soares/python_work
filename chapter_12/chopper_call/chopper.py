import pygame


class Chopper:
    def __init__(self, cc_game):
        self.screen = cc_game.screen
        self.settings = cc_game.settings
        self.screen_rect = self.screen.get_rect()     

        self.image = pygame.image.load('chapter_12/chopper_call/images/chopper-pq.bmp')
        self.rect = self.image.get_rect()

        self.rect.midleft = self.screen_rect.midleft

        self.moving_up = False
        self.moving_down = False


    def update(self):
        if self.moving_up and self.rect.top > self.screen_rect.top:
            self.rect.y -= self.settings.chopper_speed
        if self.moving_down and self.rect.bottom < self.screen_rect.bottom:
            self.rect.y += self.settings.chopper_speed


    def blitme(self):
        self.screen.blit(self.image, self.rect)
