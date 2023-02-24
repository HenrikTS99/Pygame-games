import pygame
from cfg import *
from entity import Entity
from cfg import *

class Slime(Entity):
    def __init__(self, group, damage_player):
        super().__init__(group)
        self.sprite_type = 'enemy'
        self.enemy_type = 'slime'
        self.health = slime_data[self.slime_type]['health']
        self.image = pygame.image.load(slime_data[self.slime_type]['graphic']).convert_alpha()
        self.img_flipped = pygame.transform.flip(self.image, True, False)
        self.right = True

        # invincibility timer
        self.vulnerable = True
        self.hit_time = None
        self.invincibility_duration = 300

        # player interaction
        self.damage_player = damage_player

    def actions(self, player):
        self.direction = self.get_player_direction(player)[1]

        if self.hitbox.colliderect(player.hitbox):
            self.damage_player(slime_data['GreenSlime']['attack_damage'])

    def animate(self):
        if not self.vulnerable:
            #hit animation
            alpha = self.wave_value()
            self.image.set_alpha(alpha)
        else:
            self.image.set_alpha(255)

    def cooldown(self):
        current_time = pygame.time.get_ticks()
        if not self.vulnerable:
            if current_time - self.hit_time >= self.invincibility_duration:
                self.vulnerable = True

    def get_damage(self, attack_type, full_weapon_damage):
        if self.vulnerable:
            #self.direction = self.get_player_direction(player)
            if attack_type == 'weapon':
                self.health -= full_weapon_damage
            self.hit_time = pygame.time.get_ticks()
        self.vulnerable = False

    def hit_reaction(self):
        if not self.vulnerable:
            self.direction *= -slime_data['GreenSlime']['resistance']

    def enemy_update(self, player):
        self.actions(player)

class GreenSlime(Slime):
    def __init__(self, pos, group, damage_player):
        self.slime_type = 'GreenSlime'
        super().__init__(group, damage_player)

        self.image = pygame.transform.scale(self.image, (480//5, 330//5))

        #movement
        self.rect = self.image.get_rect(topleft=pos)
        self.hitbox = self.rect.inflate(-20, -15)

    def update(self):
        self.hit_reaction()
        self.move(slime_data[self.slime_type]['speed'])
        self.cooldown()
        self.animate()
        self.flip_img()

class MushroomSlime(Slime):
    def __init__(self, pos, group, damage_player):
        self.slime_type = 'MushroomSlime'
        super().__init__(group, damage_player)
        self.damage_player = damage_player
        self.group = group

        self.image = pygame.transform.scale(self.image, (567//4, 441//4))
        self.spawn_puddles = self.spawn_puddle()

        #movement
        self.rect = self.image.get_rect(topleft=pos)
        self.hitbox = self.rect.inflate(-20, -15)

    def spawn_puddle(self):
        while True:
            for i in range(10):
                yield
            pos = self.rect.center
            ToxicPuddle(pos, self.group, self.damage_player)

    def update(self):
        self.hit_reaction()
        self.move(slime_data[self.slime_type]['speed'])
        self.cooldown()
        self.animate()
        self.flip_img()
        self.spawn_puddle()
        next(self.spawn_puddles)


class ToxicPuddle(Entity):
    def __init__(self, pos, group, damage_player):
        super().__init__(group)
        self.sprite_type = 'toxic_puddle'
        self.enemy_type = 'toxic_puddle'
        self.image = pygame.image.load(r'resources\puddletoxic2.png').convert_alpha()
        self.image = pygame.transform.scale(self.image, (286 // 3.5, 269 // 3.5))
        self.rect = self.image.get_rect(center=pos)
        self.hitbox = self.rect.inflate(-10, -10)
        self.vulnerable = True
        self.health = 10

        self.damage = 5
        self.damage_player = damage_player
        self.despawn_time = 4000

        self.time_alive = pygame.time.get_ticks()

        self.alpha = 255

    def actions(self, player):
        if self.hitbox.colliderect(player.feet_hitbox):
            self.damage_player(self.damage)

    def despawn_timer(self):
        current_time = pygame.time.get_ticks()
        self.spawn_time = pygame.time.get_ticks()
        if current_time - self.time_alive >= self.despawn_time:
            self.fade_out()


    def fade_out(self):

        self.image.set_alpha(self.alpha)
        self.alpha -= 0.5
        if self.alpha <= 80:
            self.kill()

    def enemy_update(self, player):
        self.actions(player)
        self.despawn_timer()
        # self.fade_out()





