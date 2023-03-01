import pygame
from cfg import *
import math
from debug import debug

class Knife(pygame.sprite.Sprite):
    def __init__(self, player, direction, group):
        super().__init__(group)
        self.sprite_type = 'weapon'
        self.right = direction
        self.player_speed = player.stats['speed']
        self.image = pygame.image.load(weapon_data['Knife']['graphic']).convert_alpha()
        self.image = pygame.transform.scale(self.image, (258 // 7, 716 // 7))
        #self.rect = self.image.get_rect(midright=player.rect.midright + pygame.math.Vector2(0, 50))
        #self.hitbox = self.rect.inflate(-20, -10)
        self.direction = pygame.math.Vector2()
        self.spawn = True
        self.time_alive = pygame.time.get_ticks()



        #placement
        if self.right:
            self.image = pygame.transform.rotate(self.image, -90)
            self.rect = self.image.get_rect(midright=player.rect.midright + pygame.math.Vector2(60, 15))
            self.hitbox = self.rect.inflate(-20, -10)

        else:
            self.image = pygame.transform.rotate(self.image, 90)
            self.rect = self.image.get_rect(midleft=player.rect.midleft + pygame.math.Vector2(-60, 15))
            self.hitbox = self.rect.inflate(-20, -10)

    def weapon_timer(self):
        current_time = pygame.time.get_ticks()

        if self.spawn:
            self.spawn_time = pygame.time.get_ticks()
            if current_time - self.time_alive >= weapon_data['Knife']['time_alive']:
                self.spawn = False
                self.kill()

    def move(self, speed, player_speed):
        if self.right:
            self.hitbox.x += speed
        else:
            self.hitbox.x -= speed
        self.rect.center = self.hitbox.center

        # pygame.draw.rect(screen, (255, 0, 0), self.hitbox, 1)
        # pygame.draw.rect(screen, (0, 0, 255), self.rect, 1)

    def update(self):
        self.move(weapon_data['Knife']['speed'], self.player_speed)
        self.spawn_time = pygame.time.get_ticks()
        self.weapon_timer()




class Fireball(pygame.sprite.Sprite):
    def __init__(self, player, group):
        super().__init__(group)
        self.sprite_type = 'weapon'
        self.image = pygame.image.load(weapon_data['Fireball']['graphic']).convert_alpha()
        self.image = pygame.transform.scale(self.image, (494 // 6, 505 // 6))
        self.rect = self.image.get_rect()
        self.hitbox = self.rect.inflate(-20, -20)
        self.direction = pygame.math.Vector2()

        self.spawn = True
        self.time_alive = pygame.time.get_ticks()


        self.angle = 0
        self.radius = 250

    def attack_timer(self):
        current_time = pygame.time.get_ticks()

        if self.spawn:
            self.spawn_time = pygame.time.get_ticks()
            if self.time_alive >= weapon_data['Fireball']['time_alive'] < 10000:
                if current_time - self.time_alive >= weapon_data['Fireball']['time_alive']:
                    self.spawn = False
                    self.kill()

    def move(self, player):
        self.center_of_rotation = player.hitbox.center
        self.hitbox.x = self.radius * math.sin(self.angle) + self.center_of_rotation[0]
        self.hitbox.y = self.radius * math.cos(self.angle) + self.center_of_rotation[1]
        self.angle += weapon_data['Fireball']['speed']
        self.rect.center = self.hitbox.center

        pygame.draw.rect(screen, (255, 0, 0), self.hitbox, 1)
        pygame.draw.rect(screen, (0, 0, 255), self.rect, 1)

        self.angle += 0.05

    def weapon_update(self, player):
        self.move(player)
        if self.spawn:
            self.spawn_time = pygame.time.get_ticks()
        self.attack_timer()

class Staff(pygame.sprite.Sprite):
    def __init__(self, player, group):
        super().__init__(group)
        self.sprite_type = 'weapon'
        self.image = pygame.image.load(weapon_data['Fireball']['graphic']).convert_alpha()
        self.image = pygame.transform.scale(self.image, (494 // 8, 505 // 8))
        self.rect = self.image.get_rect()
        self.hitbox = self.rect.inflate(-20, -20)
        self.direction = pygame.math.Vector2()

        self.spawn = True
        self.time_alive = pygame.time.get_ticks()
        self.speed = 1

    def move(self, player):

        self.rect.center = self.hitbox.center

        pygame.draw.rect(screen, (255, 0, 0), self.hitbox, 1)
        pygame.draw.rect(screen, (0, 0, 255), self.rect, 1)

    def weapon_update(self, player):
        self.move(player)
        if self.spawn:
            self.spawn_time = pygame.time.get_ticks()
        self.attack_timer()


class WeaponSpawner:
    def __init__(self, weapon, player, camera_group, attack_sprites, player_cooldown):
        self.player = player
        self.camera_group = camera_group
        self.attack_sprites = attack_sprites
        self.weapon = weapon
        self.player_cooldown = player_cooldown
        self.active_weapon = None
        self.spawn_time = pygame.time.get_ticks()
        # self.right = player.right


    def attack_timer(self):

        weapon_name = str(self.weapon).split('.')[-1][:-2]
        current_time = pygame.time.get_ticks()

        if not self.active_weapon:
            if current_time - self.spawn_time >= weapon_data[weapon_name]['cooldown'] + self.player_cooldown:
                if self.weapon == Knife:
                    self.right = self.player.right
                    self.active_weapon = self.weapon(self.player, self.right, [self.camera_group, self.attack_sprites])
                    if weapon_data[weapon_name]['upgrade_tier'] >= 5:
                        print('SECOND KNIFE')
                        self.right = not self.right
                        self.active_weapon2 = self.weapon(self.player, self.right, [self.camera_group, self.attack_sprites])

                else:
                    self.active_weapon = self.weapon(self.player, [self.camera_group, self.attack_sprites])

        if self.active_weapon and not self.active_weapon.spawn:
            self.active_weapon = False
            self.spawn_time = pygame.time.get_ticks()

    def update(self):
        self.attack_timer()



