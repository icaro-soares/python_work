import pygame


class Ship:
    def __init__(self, ss_game):
        self.screen = ss_game.screen
        self.screen_rect = self.screen.get_rect()

        self.settings = ss_game.settings

        self.image = pygame.image.load(
            'chapter_12/space_ship/images/purple_spaceship.bmp'
            )
        self.rect = self.image.get_rect()

        self.rect.center = self.screen_rect.center

        self.moving_right = False
        self.moving_left = False

        self.moving_up = False
        self.moving_down = False


    def update(self):
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.rect.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.rect.x -= self.settings.ship_speed
        if self.moving_up and self.rect.top > self.screen_rect.top:
            self.rect.y -= self.settings.ship_speed
        if self.moving_down and self.rect.bottom < self.screen_rect.bottom:
            self.rect.y += self.settings.ship_speed


    def blitme(self):
        self.screen.blit(self.image, self.rect)
