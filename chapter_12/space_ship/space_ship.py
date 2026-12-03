import sys

import pygame

from settings import Settings
from ship import Ship


class SpaceShip:

    def __init__(self):
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Space Ship")
        self.ship = Ship(self)
        self.clock = pygame.time.Clock()


    def run_game(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()

            self.screen.fill(self.settings.bg_color)
            self.ship.blitme()
            pygame.display.flip()

            self.clock.tick(60)


if __name__ == '__main__':
    ss = SpaceShip()
    ss.run_game()
