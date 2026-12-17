import pygame

from pygame.sprite import Sprite


class Bullet(Sprite):
    def __init__(self, cc_game):
        super().__init__()
        self.screen = cc_game.screen
        self.settings = cc_game.settings
        self.color = self.settings.bullet_color

        self.rect = pygame.Rect(0, 0, self.settings.bullet_width,
                                self.settings.bullet_height)
        self.rect.midright = cc_game.chopper.rect.midright

        self.x = self.rect.x


    def update(self):
        self.x += self.settings.bullet_speed
        self.rect.x = self.x


    def draw_bullet(self):
        pygame.draw.rect(self.screen, self.color, self.rect)
