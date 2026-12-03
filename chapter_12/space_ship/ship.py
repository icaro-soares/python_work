import pygame


class Ship:
    def __init__(self, ss_game):
        self.screen = ss_game.screen
        self.settings = ss_game.settings
        self.screen_rect = ss_game.screen.get_rect()

        self.image = pygame.image.load('images/purple_spaceship.bmp')
        self.rect = self.image.get_rect()

        self.rect.center = self.screen_rect.center

        self.x = float(self.rect.x)

        self.moving_right = False
        self.moving_left = False


    def update(self):
        if self.moving_right:
            self.x += self.settings.ship_speed
        elif self.moving_left:
            self.x -= self.settings.ship_speed

        self.rect.x = self.x


    def blitme(self):
        self.screen.blit(self.image, self.rect)
