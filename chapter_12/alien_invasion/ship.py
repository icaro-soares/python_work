import pygame


class Ship:
    """Classe responsável pela espaçonave"""
    def __init__(self, ai_game):
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()

        self.image = pygame.image.load('images/ship.bmp')
        self.rect = self.image.get_rect()

        self.rect.midbottom = self.screen_rect.midbottom

        #Flag de movimento; começa com a espaçonave que não está se movendo
        self.moving_right = False
        self.moving_left = False


    def update(self):
        # Atualiza a posição da espaçonave com base no flag de movimento
        if self.moving_right:
            self.rect.x += 1
        elif self.moving_left:
            self.rect.x -= 1


    def blitme(self):
        """Responsável para desenhar a espaçonave"""
        self.screen.blit(self.image, self.rect)
