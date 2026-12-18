import sys
import pygame


from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien


class AlienInvasion:
    """Classe principal para controlar o jogo"""
    def __init__(self):
        # Inicializa os atributos principais
        pygame.init()
        self.settings = Settings()

        
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        

        """
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.settings.screen_width = self.screen.get_rect().width
        self.settings.screen_height = self.screen.get_rect().height
        """

        pygame.display.set_caption("Alien Invasion")

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()

        self._create_fleet()
        self.clock = pygame.time.Clock()


    def run_game(self):
        """Classe que vai inicializar o jogo"""
        while True:
            # Loop principal do jogo
            self._check_events() # Controla os eventos
            self.ship.update() # Atualiza a posição da nave na tela
            self._update_bullets()                
            self.bullets.update() # Atualiza tudo que acontece com as balas
            self._update_screen() # Atualiza a tela

            self.clock.tick(60) # Controla a taxa de quadros do jogo


    def _check_events(self):
        for event in pygame.event.get():
            # Loop para controlar o que cada evento faz
            if event.type == pygame.QUIT:
                sys.exit()
            # Detecta a tecla pressionada
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            # Detecta a tecla não pressionada
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)


    def _check_keydown_events(self, event):
        # Move a espaço nave para direita
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_q:
            sys.exit()
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()


    def _check_keyup_events(self, event):
        # Move a espaço nave para esquerda
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False


    def _fire_bullet(self):
        # Atira as balas
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)


    def _update_bullets(self):
        self.bullets.update()

        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)


    def _create_fleet(self):
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size

        current_x, current_y = alien_width, alien_height
        while current_y < (self.settings.screen_height - 3 * alien_height):
            while current_x < (self.settings.screen_width - 2 * alien_width):
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_width
            current_x = alien_width
            current_y += 2 * alien_height


    def _create_alien(self, x_position, y_position):
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)


    def _update_screen(self):
        self.screen.fill(self.settings.bg_color)  # Configurações de cor do BG
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()

        self.ship.blitme()
        self.aliens.draw(self.screen)# Desenha a espaçonave na tela

        pygame.display.flip()  # Deixa a tela desenhada mais recentemente visível


if __name__ == '__main__':
    """Instancia o jogo para rodar na máquina"""
    ai = AlienInvasion()
    ai.run_game()
