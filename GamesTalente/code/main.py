from settings import *
from level import Level
from pytmx.util_pygame import load_pygame
from os.path import join


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.screen = pygame.display.set_caption("Dungeon Adventure 2D")
        self.clock = pygame.time.Clock()
        self.event_type = []

        self.maps = {0: load_pygame(join('data', 'tmx', 'home.tmx')), 1: load_pygame(join('data', 'tmx', 'level1.tmx'))}
        self.stage = Level(self.maps[0], self.maps[1])

    def run(self):
        fps_rate = self.clock.tick(80) / 1000
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    self.event_type.append("mouse_button_down")



            self.stage.run(fps_rate, self.event_type, self.maps[0], self.maps[1])

            if self.stage.mission == True:
                for sprite in self.stage.enemy_sprites:
                    if sprite.rect.colliderect(self.stage.player.hitbox_rect):
                        self.stage.check_player_health_and_damage() 
            pygame.display.update()
            self.event_type = []


if __name__ == "__main__":
    game = Game()
    game.run()
