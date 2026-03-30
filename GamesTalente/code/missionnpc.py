from settings import *
from os.path import join

class MissionNpc(pygame.sprite.Sprite):
    def __init__(self, pos, groups, old_dense_sprites):
        super().__init__(groups)
        ## create npc
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image = pygame.image.load(join('garaphics', 'missionnpc_.png'))
        self.rect = self.image.get_frect(topleft=pos)

        # get access to the group dense_sprites
        self.old_dense_sprites = old_dense_sprites
        
        # gravity
        self.gravity = 65
    
    def move(self, fps_rate): 
        check_for_ground = self.check_for_ground()
        if check_for_ground == False:
            self.rect.y += self.gravity * fps_rate
    
    def check_for_ground(self):
        self.rect.y += 1
        for sprite in self.old_dense_sprites:
            if sprite.rect.colliderect(self.rect):
                self.rect.y -= 1
                return True
        self.rect.y -= 1
        return False
    
    def update(self, fps_rate):
        self.move(fps_rate)
    