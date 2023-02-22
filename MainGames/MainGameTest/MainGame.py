import pygame

import sys
from random import randint
import debug

pygame.init()
infoObject = pygame.display.Info()
screen = pygame.display.set_mode((infoObject.current_w, infoObject.current_h))
FPS = 60
clock = pygame.time.Clock()




class Slime(pygame.sprite.Sprite):
    def __init__(self, pos, group):
        super().__init__(group)
        self.image = pygame.image.load(r'resources/greenslime.png').convert_alpha()
        self.image = pygame.transform.scale(self.image, (480//5, 330//5))
        self.rect = self.image.get_rect(topleft=pos)
        self.right = False
        self.direction = pygame.math.Vector2()
        self.speed = 1


class Player(pygame.sprite.Sprite):
    def __init__(self, pos, group):
        super().__init__(group)
        self.image = pygame.image.load(r'resources\player_test_small.png').convert_alpha()
        self.image = pygame.transform.scale(self.image, (200 // 2, 460 // 2))
        self.img_flipped = pygame.transform.flip(self.image, True, False)
        self.right = False
        self.rect = self.image.get_rect(center=pos)
        self.hitbox = self.rect
        self.direction = pygame.math.Vector2()
        self.speed = 6



    def input(self):
        keys = pygame.key.get_pressed()
        if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and self.rect.center[0] > 275:
            self.direction.x = -1
        elif (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and self.rect.center[0] < 3300:
            self.direction.x = 1
        else:
            self.direction.x = 0
        if (keys[pygame.K_UP] or keys[pygame.K_w]) and self.rect.center[1] > 110:
            self.direction.y = -1
        elif (keys[pygame.K_DOWN] or keys[pygame.K_s]) and self.rect.center[1] < 2740:
            self.direction.y = 1
        else:
            self.direction.y = 0

        if self.direction.x > 0 and self.right == False:
            self.right = True
            self.image = self.img_flipped = pygame.transform.flip(self.image, True, False)
        elif self.direction.x < 0 and self.right == True:
            self.right = False
            self.image = self.img_flipped = pygame.transform.flip(self.image, True, False)


    def update(self):
        self.input()
        if self.direction.magnitude() != 0:
            self.direction = self.direction.normalize()
        self.rect.center += self.direction * self.speed


class CameraGroup(pygame.sprite.Group):
    def __init__(self):
        super().__init__()
        self.display_surface = pygame.display.get_surface()

        # camera offset
        self.offset = pygame.math.Vector2()
        self.half_w = self.display_surface.get_size()[0]//2
        self.half_h = self.display_surface.get_size()[1] // 2
        #background
        self.background = pygame.image.load(r'resources\background.png').convert_alpha()
        self.background = pygame.transform.scale(self.background, (5000 / 1.4, 4000 / 1.4))
        self.background_rect = self.background.get_rect(topleft = (0,0))
        # BACKGROUND IS 3571, 2857
        print(self.background_rect[2])


    def center_target_camera(self, target):
        self.offset.x = target.rect.centerx - self.half_w
        self.offset.y = target.rect.centery - self.half_h

        self.offset.x = max(0, min(+(self.background_rect[2]) - infoObject.current_w, self.offset.x))
        self.offset.y = max(0, min(+(self.background_rect[3]) - infoObject.current_h, self.offset.y))


    def custom_draw(self, player):

        self.center_target_camera(player)
        #background
        background_offset = self.background_rect.topleft - self.offset
        self.display_surface.blit(self.background, background_offset)
        debug.debug(Player.rect, 10, 80)
        pygame.draw.rect(screen, (255, 0, 0), Player.rect, 2)
        # limit scrolling to map size


        #active elements
        for sprite in sorted(self.sprites(), key = lambda sprite: sprite.rect.bottom):
            offset_pos = sprite.rect.topleft - self.offset
            self.display_surface.blit(sprite.image, offset_pos)


camera_group = CameraGroup()
Player = Player((infoObject.current_w/2, infoObject.current_h/2), camera_group)

for i in range(10):
    random_x = randint(0, 4000)
    random_y = randint(0, 2000)
    Slime((random_x, random_y), camera_group)


while True:

    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            pygame.quit()
            sys.exit()

    camera_group.update()
    camera_group.custom_draw(Player)

    pygame.display.update()
    clock.tick(FPS)





