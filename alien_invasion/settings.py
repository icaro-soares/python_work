class Settings:
    """Classe que controla as configurações do jogo"""
    def __init__(self):
        # Configuações da tela
        self.screen_width = 800
        self.screen_height = 600
        self.bg_color = (230, 230, 230)

        #Configurações da espaçonave
        self.ship_speed = 1.5

        # Configurações do projétil
        self.bullet_speed = 2.0
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3
                