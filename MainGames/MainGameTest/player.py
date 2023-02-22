import pygame
from cfg import *
from entity import Entity


class Player(Entity):
    def __init__(self, pos, group, create_attack):
        super().__init__(group)
        self.image = pygame.image.load(r'resources\player_test_small.png').convert_alpha()
        self.image = pygame.transform.scale(self.image, (200 // 2, 460 // 2))
        self.img_flipped = pygame.transform.flip(self.image, True, False)
        self.right = False
        self.rect = self.image.get_rect(center=pos)
        self.hitbox = self.rect.inflate(-50, -50)
        self.feet_hitbox = self.rect.move(0, 90)
        self.feet_hitbox = self.feet_hitbox.inflate(-10, -180)

        self.attacking = False
        self.attack_time = None
        #self.attack_cooldown = 500
        #weapon
        self.create_attack = create_attack
        self.destroy_attack = None
        self.knife = weapon_data['Knife']

        #stats
        self.stats = {'speed': 6, 'health': 100, 'attack': 1, 'attack_cooldown': 500, 'pickup_range': 300}
        self.max_stats = {'speed': 16, 'health': 300, 'attack': 100, 'attack_cooldown': 50, 'pickup_range': 900}
        self.health = self.stats['health']
        self.exp = 15
        self.max_xp = 20

        # damage timer
        self.vulnerable = True
        self.hurt_time = None
        self.invulnerability_duration = 500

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

        if keys[pygame.K_SPACE] and not self.attacking:
            self.attacking = True
            self.attack_time = pygame.time.get_ticks()
            self.create_attack()


    def cooldown(self):
        current_time = pygame.time.get_ticks()

        if self.attacking:
            if current_time - self.attack_time >= self.stats['attack_cooldown'] + self.knife['cooldown']:
                self.attacking = False
                # self.destroy_attack()

        if not self.vulnerable:
            if current_time - self.hurt_time >= self.invulnerability_duration:
                self.vulnerable = True
                print(self.hurt_time)

    def animate(self):
        #flicker
        if not self.vulnerable:
            alpha = self.wave_value()
            self.image.set_alpha(alpha)
        else:
            self.image.set_alpha(255)

    def get_full_weapon_damage(self):
        base_damage = self.stats['attack']
        weapon_damage = self.knife['damage']
        # weapon_damage = weapon_data[self.weapon]['damage]
        return base_damage + weapon_damage

    def check_death(self):
        if self.health <= 0:
            print('dead')
            self.health = self.stats['health']
            return True

        else:
            return False

    def update(self):
        self.input()
        self.move(self.stats['speed'])
        self.cooldown()
        self.animate()
        self.flip_img()
        self.check_death()
        self.feet_hitbox.center = self.hitbox.midbottom




