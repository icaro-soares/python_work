import pygame


class Ship:
    """Classe responsável pela espaçonave"""
    def __init__(self, ai_game):
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = self.screen.get_rect()

        self.image = pygame.image.load('chapter_12/alien_invasion/images/ship.bmp')
        self.rect = self.image.get_rect()

        self.rect.midbottom = self.screen_rect.midbottom

        # Armazena um float para posição atual da espaçonave
        self.x = float(self.rect.x)

        #Flag de movimento; começa com a espaçonave que não está se movendo
        self.moving_right = False
        self.moving_left = False


    def update(self):
        # Atualiza a posição da espaçonave com base no flag de movimento
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed

        # Atualiza o objeto rect de x
        self.rect.x = self.x


    def blitme(self):
        """Responsável para desenhar a espaçonave"""
        self.screen.blit(self.image, self.rect)
