import pygame
from cfg import *
from entity import Entity
from cfg import *
from items import ExpOrb

class Slime(Entity):
    def __init__(self, pos, group, damage_player):
        super().__init__(group)
        self.sprite_type = 'enemy'

        self.image = pygame.image.load(r'resources\slime.png').convert_alpha()
        self.image = pygame.transform.scale(self.image, (480//5, 330//5))
        self.img_flipped = pygame.transform.flip(self.image, True, False)
        self.right = True
        #stats
        self.speed = 3
        self.health = 20
        self.attack_damage = 5
        self.resistance = 3
        # invincibility timer
        self.vulnerable = True
        self.hit_time = None
        self.invincibility_duration = 300

        #movement
        self.rect = self.image.get_rect(topleft=pos)
        self.hitbox = self.rect.inflate(-20, -15)
        #self.coords = pygame.math.Vector2(self.hitbox.center)

        # player interaction
        self.damage_player = damage_player

    def actions(self, player):
        self.direction = self.get_player_direction(player)[1]

        if self.hitbox.colliderect(player.hitbox):
            self.damage_player(self.attack_damage)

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


    def get_damage(self, player, attack_type, full_weapon_damage):
        if self.vulnerable:
            #self.direction = self.get_player_direction(player)
            if attack_type == 'weapon':
                self.health -= full_weapon_damage

            else:
                pass
            self.hit_time = pygame.time.get_ticks()
        self.vulnerable = False
        # return player.stats['attack'] + weapon_data[attack_weapon]['damage']


    def hit_reaction(self):
        if not self.vulnerable:
            self.direction *= -self.resistance

    def update(self):
        self.hit_reaction()
        self.move(self.speed)
        #self.check_death()
        self.cooldown()
        self.animate()
        self.flip_img()

    def enemy_update(self, player):
        #self.get_status(player)
        self.actions(player)




