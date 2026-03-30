from settings import *

class Sprites_pub(pygame.sprite.Group):
    def __init__(self):
        super().__init__()
        self.screen = pygame.display.get_surface()
        self.offset = Vector2()
    
    def draw(self, player_pos):
        self.offset.x = -(player_pos[0] - WIDTH / 2)
        self.offset.y = -(player_pos[1] - HEIGHT / 2)
        for sprite in self:
            offset_pos = sprite.rect.topleft + self.offset
            if sprite.image is None:
                print('Fehler!:', sprite)
            self.screen.blit(sprite.image, offset_pos) 

class Sprites_NPCs(pygame.sprite.Group):
    def __init__(self):
        super().__init__()
