from settings import *
from sprites import Sprites
from player import Player
from groups import Sprites_pub
from missionnpc import MissionNpc
from groups import Sprites_NPCs
from os.path import join
from zombie import Zombie
import time

class Level:
    def __init__(self, map1, map2):
        self.screen = pygame.display.get_surface()

        # sprite groups
        self.sprites_pub = Sprites_pub()
        self.old_dense_sprites = pygame.sprite.Group()
        self.new_dense_sprites = pygame.sprite.Group()
        self.npc_sprites = Sprites_NPCs()
        self.enemy_sprites = pygame.sprite.Group()

        self.mission = False
        self.player_created = False
        self.missionnpc_created = False
        self.number = 0
        self.number2 = 0
        self.zombies = []

        
        self.setup(map1, map2)

    def setup(self, map1, map2):
        if self.mission == False:
            for x, y, surf in map1.get_layer_by_name("Terrain").tiles():
                Sprites((x * TILE_SIZE, y * TILE_SIZE), surf, (self.sprites_pub, self.old_dense_sprites))
            

            while self.number < 5:
                for obj in map1.get_layer_by_name("entitys"):
                    if obj.name == "missionnpc" and self.missionnpc_created == False:
                        self.missionnpc = MissionNpc((obj.x, obj.y), (self.npc_sprites, self.sprites_pub), self.old_dense_sprites)
                        self.missionnpc_created = True
                    if obj.name == "player" and self.player_created == False and self.missionnpc_created == True:
                        self.player = Player((obj.x, obj.y), self.sprites_pub, self.old_dense_sprites, self.mission, self.new_dense_sprites)
                        self.player_created = True
                self.number += 1

        ## if player clicked npc
        if self.mission == True:
            del self.missionnpc
            del self.player
            self.missionnpc_created = False
            self.player_created = False
            for sprite in self.old_dense_sprites:
                sprite.image.set_alpha(0)

            for x, y, surf in map2.get_layer_by_name('Terrain').tiles():
                Sprites((x * TILE_SIZE, y * TILE_SIZE), surf, (self.sprites_pub, self.new_dense_sprites))
            while self.number2 < 5:
                for obj in map2.get_layer_by_name('entitiys'):
                    if obj.name == 'player' and self.player_created == False:
                        self.player = Player((obj.x, obj.y), self.sprites_pub, self.old_dense_sprites, self.mission, self.new_dense_sprites)
                        self.player_norm_health = self.player.norm_health
                        self.player_actual_health = self.player_norm_health
                        self.player_created = True
                    if obj.name == 'zombie1' and self.player_created == True:
                        self.zombie1 = Zombie((obj.x, obj.y), (self.sprites_pub, self.enemy_sprites), self.new_dense_sprites, self.player.rect.x, self.player.rect.y)
                    if obj.name == 'zombie2' and self.player_created == True:
                        self.zombie2 = Zombie((obj.x, obj.y), (self.enemy_sprites, self.sprites_pub), self.new_dense_sprites, self.player.rect.x, self.player.rect.y)
                    if obj.name == 'zombie3' and self.player_created == True:
                        self.zombie3 = Zombie((obj.x, obj.y), (self.enemy_sprites, self.sprites_pub), self.new_dense_sprites, self.player.rect.x, self.player.rect.y)
                    if obj.name == 'zombie4' and self.player_created == True:
                        self.zombie4 = Zombie((obj.x, obj.y), (self.enemy_sprites, self.sprites_pub), self.new_dense_sprites, self.player.rect.x, self.player.rect.y)
                    if obj.name == 'zombie5' and self.player_created == True:
                        self.zombie5 = Zombie((obj.x, obj.y), (self.enemy_sprites, self.sprites_pub), self.new_dense_sprites, self.player.rect.x, self.player.rect.y)
                    if obj.name == 'zombie6' and self.player_created == True:
                        self.zombie6 = Zombie((obj.x, obj.y), (self.enemy_sprites, self.sprites_pub), self.new_dense_sprites, self.player.rect.x, self.player.rect.y)
            

                self.number2 += 1


    def check_for_event(self, event_type, map1, map2):
        for event in event_type:
            if event == "mouse_button_down":
                mouse_pos = pygame.mouse.get_pos()

                # check if missionnpc is created, otherwise the Player wouldn't be able to click, while inside of the level
                if self.missionnpc_created == True:
                    offset = self.sprites_pub.offset
                    npc_screen_pos = self.missionnpc.rect.topleft + offset
                    npc_rect_screen = self.missionnpc.rect.copy()
                    npc_rect_screen.topleft = npc_screen_pos

                    if npc_rect_screen.collidepoint(mouse_pos):
                        self.mission = True
                        self.setup(map1, map2)

    def check_player_health_and_damage(self):
        self.player_actual_health -= 0.1

        if self.player_actual_health < 0:
            pass
        

    def run(self, fps_rate, event_type, map1, map2):
        self.check_for_event(event_type, map1, map2)
        self.screen.fill("#238DCA")
        self.sprites_pub.update(fps_rate)
        self.sprites_pub.draw(self.player.rect.center)