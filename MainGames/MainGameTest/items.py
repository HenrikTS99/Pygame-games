import pygame
from cfg import *
from entity import Entity
from cfg import *


class ExpOrb(Entity):
    def __init__(self, pos, player, group):
        super().__init__(group)
        self.sprite_type = 'exp'
        self.image = pygame.image.load(r'resources\exp.png').convert_alpha()
        self.image = pygame.transform.scale(self.image, (150 // 2, 150 // 2))
        self.rect = self.image.get_rect(center=pos)
        self.hitbox = self.rect.inflate(-10, -10)
        self.speed = player.stats['speed'] + 2
        self.follow_radius = player.stats['pickup_range']
        self.current_time = 0

    def actions(self, player):
        distance = self.get_player_direction(player)[0]
        if distance <= self.follow_radius:
            self.direction = self.get_player_direction(player)[1]
            if self.hitbox.colliderect(player.hitbox):
                player.exp += 5
                self.kill()
        else:
            pass

            """self.current_time = pygame.time.get_ticks()
            while self.current_time < 2000:
                self.hitbox.y += 1
            if self.current_time in range(2000,4000):
                self.hitbox.y -= 1
            if self.current_time >= 4000:
                self.current_time = 0
                self.current_time = pygame.time.get_ticks()

                #self.current_time = self.current_time - 4000

            print(self.current_time)"""

    def update(self):
        self.move(self.speed)

    def exp_update(self, player):
        self.actions(player)


class HealthDrop(Entity):
    def __init__(self, pos, player, group):
        super().__init__(group)
        self.sprite_type = 'health'
        self.image = pygame.image.load(r'resources\health.png').convert_alpha()
        self.image = pygame.transform.scale(self.image, (820 // 8, 512 // 8))
        self.rect = self.image.get_rect(center=pos)
        self.hitbox = self.rect.inflate(-10, -10)
        self.speed = player.stats['speed'] + 2
        self.follow_radius = player.stats['pickup_range']-100
        self.health_drop_points = 10

    def actions(self, player):
        distance = self.get_player_direction(player)[0]
        if distance <= self.follow_radius and player.health < player.stats['health']:
            self.direction = self.get_player_direction(player)[1]
            if self.hitbox.colliderect(player.hitbox):
                if player.health <= player.stats['health'] - self.health_drop_points:
                    player.health += self.health_drop_points
                else:
                    player.health += player.stats['health'] - player.health
                self.kill()

    def update(self):
        self.move(self.speed)

    def health_update(self, player):
        self.actions(player)





"""class Item(pygame.sprite.Sprite):
    def __init__(self, player, group):
        super().__init__(group)
        
    
    def actions(self, player):
        distance = self.get_player_direction(player)[0]
        if distance <= self.follow_radius:
            self.direction = self.get_player_direction(player)[1]
        if self.hitbox.colliderect(player.hitbox):
            player.health += 5
            self.kill()

    def update(self):
        self.move(self.speed)"""