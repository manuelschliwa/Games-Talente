from settings import *

class Sprites2(pygame.sprite.Sprite): 
    def __init__(self, pos, surf, groups):
        super().__init__(groups)
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image = surf
        self.rect = self.image.get_frect(topleft=pos)
        

