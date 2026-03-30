from settings import *
from os.path import join

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, groups, old_dense_sprites, mission, new_dense_sprites):
        super().__init__(groups)
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image = pygame.image.load(join('garaphics', 'basicplayer_.png'))
        self.rect = self.image.get_frect(topleft=pos)
        self.hitbox_rect = self.rect.inflate(-50, 0)
        self.mission = False
        self.mission = mission
        self.norm_health = 100

    ## Movement
        self.direction = Vector2()
        self.speed = 85
        self.gravity = 65
     
    ## Collision detection
        self.old_dense_sprites = old_dense_sprites
        self.new_dense_sprites = new_dense_sprites

    def input(self):
        keys = pygame.key.get_pressed()
        input_direction = Vector2(0,0)

        if keys[pygame.K_a]:
            input_direction.x -= 1
        if keys[pygame.K_d]:
            input_direction.x += 1
        self.direction.x = input_direction.x

            
    def move(self, fps_rate):
        # horizontal movement
        self.hitbox_rect.x += self.direction.x * self.speed * fps_rate
        self.collision("horizontal")

        # vertical movement
            # gravity + jump
        self.check_ground = self.check_for_ground()
        if self.check_ground == False:
            self.direction.y += self.gravity * fps_rate
            self.hitbox_rect.y += self.direction.y * fps_rate
            self.direction.y += self.gravity * fps_rate
        else:
            space_bar_or_w = pygame.key.get_pressed()
            if space_bar_or_w[pygame.K_SPACE]:
                self.direction.y = -225
                self.hitbox_rect.y += self.direction.y * fps_rate
            elif space_bar_or_w[pygame.K_w]:
                self.direction.y = -225
                self.hitbox_rect.y += self.direction.y * fps_rate
            # check for vertical collisions
        self.collision("vertical")
        self.rect.center = self.hitbox_rect.center
    
    def collision(self, type_of_collision):
        if self.mission == False:
            for sprite in self.old_dense_sprites:
                if sprite.rect.colliderect(self.hitbox_rect):
                    if type_of_collision == "horizontal":
                        if self.direction.x > 0:
                            self.hitbox_rect.right = sprite.rect.left
                        if self.direction.x < 0:
                            self.hitbox_rect.left = sprite.rect.right
                    else:
                        if self.direction.y > 0:
                            self.hitbox_rect.bottom = sprite.rect.top
                            self.direction.y = 0
                        if self.direction.y < 0:
                            self.hitbox_rect.top = sprite.rect.bottom
        elif self.mission == True:
            for sprite in self.new_dense_sprites:
                if sprite.rect.colliderect(self.hitbox_rect):
                    if type_of_collision == "horizontal":
                        if self.direction.x > 0:
                            self.hitbox_rect.right = sprite.rect.left
                        if self.direction.x < 0:
                            self.hitbox_rect.left = sprite.rect.right
                    else:
                        if self.direction.y > 0:
                            self.hitbox_rect.bottom = sprite.rect.top
                            self.direction.y = 0
                        if self.direction.y < 0:
                            self.hitbox_rect.top = sprite.rect.bottom            

    ## AI von Zeile 61 bis Zeile 68
    def check_for_ground(self):
        if self.mission == False:
            self.hitbox_rect.y += 1
            for sprite in self.old_dense_sprites:
                if sprite.rect.colliderect(self.hitbox_rect):
                    self.hitbox_rect.y -= 1
                    return True
            self.hitbox_rect.y -= 1
            return False
        elif self.mission == True:
            self.hitbox_rect.y += 1
            for sprite in self.new_dense_sprites:
                if sprite.rect.colliderect(self.hitbox_rect):
                    self.hitbox_rect.y -= 1
                    return True
            self.hitbox_rect.y -= 1
            return False            

    def update(self, fps_rate):
        self.input()
        self.move(fps_rate)
        