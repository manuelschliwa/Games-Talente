from settings import *
from os.path import join

class Zombie(pygame.sprite.Sprite):
    def __init__(self, pos, groups, new_dense_sprites, player_x, player_y):
        super().__init__(groups)
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image = pygame.image.load(join('garaphics', 'basiczombie_.png'))
        self.rect = self.image.get_frect(topleft=pos)

        # get access to: new_dense_sprites, player coordinates
        self.new_dense_sprites = new_dense_sprites
        self.player_pos = (player_x, player_y)

        # movement
        self.gravity = 500
        self.speed = 2.5
        self.direc_ = 'right'
        self.direction = Vector2(self.speed, 0)

    def move(self, fps_rate):
        if self.direc_ == 'left':
            self.direction.x = -1
        if self.direc_ == 'right':
            self.direction.x = +1

        # horizontal movement
            self.rect.x += self.direction.x * self.speed * fps_rate
        self.collision("horizontal")

        # vertical movement
        self.check_ground = self.check_for_ground()
        if self.check_ground == False:
            self.direction.y += self.gravity * fps_rate
            self.rect.y += self.direction.y * fps_rate
            self.direction.y += self.gravity * fps_rate
            # check for vertical collisions
        self.collision("vertical")
        self.direction.y = 0
        print(self.direction)
    
    def collision(self, type_of_collision):
        for sprite in self.new_dense_sprites:
            if sprite.rect.colliderect(self.rect):
                if type_of_collision == "horizontal":
                    if self.direc_ == 'right':
                        self.rect.right = sprite.rect.left
                        self.direc_ = 'left'
                    if self.direc_ == 'left':
                        self.rect.left = sprite.rect.right
                        self.direc_ = 'right'
                else:
                        self.rect.bottom = sprite.rect.top
                        self.direction.y = 0
    
    def check_for_ground(self):
        self.rect.y += 1
        for sprite in self.new_dense_sprites:
            if sprite.rect.colliderect(self.rect):
                self.rect.y -= 1
                return True
        self.rect.y -= 1
        return False

    def update(self, fps_rate):
        self.move(fps_rate)