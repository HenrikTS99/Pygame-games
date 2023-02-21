import pygame
from math import sin
from cfg import *

class Entity(pygame.sprite.Sprite):
    def __init__(self, group):
        super().__init__(group)
        self.direction = pygame.math.Vector2()


    def move(self, speed):
        if self.direction.magnitude() != 0:
            self.direction = self.direction.normalize()

        self.hitbox.x += (self.direction.x * speed)
        self.hitbox.y += (self.direction.y * speed)
        self.rect.center = self.hitbox.center

    def get_player_direction(self, player):
        enemy_vec = pygame.math.Vector2(self.rect.midbottom)
        player_vec = pygame.math.Vector2(player.rect.midbottom)
        distance = (player_vec - enemy_vec).magnitude()
        if distance > 0:
            direction = (player_vec - enemy_vec).normalize()
        else:
            direction = pygame.math.Vector2()
        return (distance, direction)

    def wave_value(self):
        value = sin(pygame.time.get_ticks())
        if value >= 0:
            return 255
        else:
            return 0

    def flip_img(self):
        # facing
        if self.direction.x > 0 and self.right == False:
            self.right = True
            self.image = self.img_flipped = pygame.transform.flip(self.image, True, False)
        elif self.direction.x < 0 and self.right == True:
            self.right = False
            self.image = self.img_flipped = pygame.transform.flip(self.image, True, False)


