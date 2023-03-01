import pygame
from cfg import *
from debug import debug
from player import Player
from Enemy import *
import random
from Weapons import *
from ui import UI
from items import *
from upgrade import Upgrade


class Level:
    def __init__(self):
        self.camera_group = CameraGroup()
        self.player = Player((infoObject.current_w / 2, infoObject.current_h / 2), self.camera_group, self.create_attack)
        self.spawner = self.slimeSpawn()
        self.game_over = False
        self.game_paused = False
        self.exp_level = 0
        self.full_weapon_damage = None

        #attack sprites
        # self.current_attack = None
        self.attack_sprites = pygame.sprite.Group()
        self.attackable_sprites = pygame.sprite.Group()

        # weapon active attack
        self.spawn_time = pygame.time.get_ticks()
        self.initiate_weapons()


        #user interface
        self.ui = UI()
        self.upgrade = Upgrade(self.player, self.active_attacks)

        self.slime = GreenSlime((100, 100), [self.camera_group, self.attackable_sprites], self.damage_player)
        self.slime = MushroomSlime((300, 100), [self.camera_group, self.attackable_sprites], self.damage_player)
        self.toxic_puddle = ToxicPuddle((500, 500), self.camera_group, self.damage_player)
        self.exp_spawned_test = 0
        # self.attack_spawn()

    def initiate_weapons(self):
        self.active_attacks = [Knife]
        self.weapon1 = None
        self.weapon2 = None

    def create_items(self):
        if self.camera_group.enemy_death:
            #self.slimes_killed = 0
            self.exp = ExpOrb(self.camera_group.enemy_pos, self.player, self.camera_group)
            self.exp_spawned_test += 1
            self.camera_group.enemy_death = False
            if random.randint(1, 15) == 1:
                self.health = HealthDrop(self.camera_group.enemy_pos, self.player, self.camera_group)

    #attack knife
    def create_attack(self):
        None
        #self.current_attack = Knife(self.player, [self.camera_group, self.attack_sprites])

    def activate_attacks(self):
        for weapons in self.active_attacks:
            current_time = pygame.time.get_ticks()
            if len(self.active_attacks) >= 1:
                if not self.weapon1:
                    self.weapon1 = WeaponSpawner(self.active_attacks[0], self.player, self.camera_group, self.attack_sprites, self.player.stats['attack_cooldown'])
                self.weapon1.update()

            if len(self.active_attacks) >= 2:
                if not self.weapon2:
                    self.weapon2 = WeaponSpawner(self.active_attacks[1], self.player, self.camera_group, self.attack_sprites, self.player.stats['attack_cooldown'])
                self.weapon2.update()

    def player_attack_logic(self):
        if self.attack_sprites:
            for attack_sprite in self.attack_sprites:
                collision_sprites = pygame.sprite.spritecollide(attack_sprite, self.attackable_sprites, False)
                if collision_sprites:
                    attack_weapon = str(attack_sprite).split()[0][1:]
                    for target_sprite in collision_sprites:
                        if target_sprite.sprite_type == 'enemy':
                            self.full_weapon_damage = self.player.stats['attack'] + weapon_data[attack_weapon]['damage']
                            target_sprite.get_damage(attack_sprite.sprite_type, self.full_weapon_damage)

    def damage_player(self, amount):
        if self.player.vulnerable:
            self.player.health -= amount
            self.player.vulnerable = False
            self.player.hurt_time = pygame.time.get_ticks()

    def player_damage_display(self):
        if not self.player.vulnerable:
            self.ui.damage_display(slime_data['GreenSlime']['attack_damage'], self.player.rect.midtop - self.camera_group.offset)

    def check_game_over(self):
        if self.player.health <= 0:
            self.game_over = True
            self.camera_group.empty()

    def reset(self):
        self.game_over = False
        self.camera_group.slimes_killed = 0
        self.player = Player((infoObject.current_w / 2, infoObject.current_h / 2), self.camera_group,
                             self.create_attack)
        self.initiate_weapons()
        self.upgrade = Upgrade(self.player, self.active_attacks)

    def level_up(self):
        if self.player.exp >= self.player.max_xp:
            self.player.exp -= self.player.max_xp
            self.player.max_xp = round(int(self.player.max_xp * 1.3), -1)
            self.upgrade_menu()
            self.exp_level += 1

    def upgrade_menu(self):
        self.game_paused = not self.game_paused

    def run(self):
        self.camera_group.custom_draw(self.player, self.game_paused)
        self.ui.display(self.player, self.exp_level)
        if self.game_paused:
            self.ui.show_stats(self.player, self.active_attacks)
            self.upgrade.update()
            if self.upgrade.upgraded:
                self.game_paused = False
                self.upgrade.upgraded = False
                # self.upgrade.active_weapons
        else:
            self.camera_group.update()
            # next(self.spawner)
            self.camera_group.enemy_update(self.player, self.ui, self.full_weapon_damage)
            self.camera_group.item_update(self.player)
            self.camera_group.weapon_update(self.player, self.active_attacks)
            self.player_attack_logic()
            self.player_damage_display()
            self.create_items()
            self.check_game_over()
            self.level_up()
            self.activate_attacks()


        # test
        # pygame.draw.rect(screen, (255, 0, 0), self.player.hitbox, 1)
        # pygame.draw.rect(screen, (255, 0, 0), self.player.rect, 1)
        # pygame.draw.rect(screen, (255, 0, 0), self.player.feet_hitbox, 1)
        #pygame.draw.rect(screen, (255, 0, 0), self.slime.hitbox, 1)
        #pygame.draw.rect(screen, (0, 0, 255), self.slime.rect, 1)

    def slimeSpawn(self):
        while True:
            for i in range(FPS):
                yield
            width = [-100, infoObject.current_w +100] # x
            height = [-100, infoObject.current_h+100] # y
            random_x = random.randint(0, infoObject.current_w)
            random_y = random.randint(0, infoObject.current_h)
            random_spawn = [(random.choice(width), random_y), (random_x, random.choice(height))]
            self.slime = GreenSlime(random.choice(random_spawn) + self.camera_group.offset, [self.camera_group, self.attackable_sprites], self.damage_player)


class CameraGroup(pygame.sprite.Group):
    def __init__(self):
        super().__init__()
        self.display_surface = pygame.display.get_surface()
        self.enemy_pos = None
        self.enemy_death = False
        self.slimes_killed = 0

        # camera offset
        self.offset = pygame.math.Vector2()
        self.half_w = infoObject.current_w // 2
        self.half_h = infoObject.current_h // 2
        #background
        self.background = pygame.image.load(r'resources\background.png').convert_alpha()
        self.background = pygame.transform.scale(self.background, (5000 / 1.4, 4000 / 1.4))
        self.background_rect = self.background.get_rect(topleft = (0,0))
        # BACKGROUND IS 3571, 2857
        # weapon
        self.spawn_time = pygame.time.get_ticks()

    def center_target_camera(self, target):
        self.offset.x = target.rect.centerx - self.half_w
        self.offset.y = target.rect.centery - self.half_h

        self.offset.x = max(0, min(+(self.background_rect[2]) - infoObject.current_w, self.offset.x))
        self.offset.y = max(0, min(+(self.background_rect[3]) - infoObject.current_h, self.offset.y))
        #return self.offset

    def custom_draw(self, player, game_paused):
        self.center_target_camera(player)

        #background
        background_offset = self.background_rect.topleft - self.offset
        self.display_surface.blit(self.background, background_offset)
        # limit scrolling to map size

        # puddle update and make sure it dosen't overlap
        toxic_puddle = [sprite for sprite in self.sprites() if
                        hasattr(sprite, 'sprite_type') and sprite.sprite_type == 'toxic_puddle']
        for puddle in toxic_puddle:
            if not game_paused:
                puddle.enemy_update(player)
            offset_pos = puddle.rect.topleft - self.offset
            self.display_surface.blit(puddle.image, offset_pos)

        #active elements
        for sprite in sorted(self.sprites(), key = lambda sprite: sprite.rect.bottom):
            if not (hasattr(sprite, 'sprite_type') and sprite.sprite_type == 'toxic_puddle'):
                offset_pos = sprite.rect.topleft - self.offset
                self.display_surface.blit(sprite.image, offset_pos)

    def enemy_update(self, player, ui, full_weapon_damage):
        enemy_sprites = [sprite for sprite in self.sprites() if hasattr(sprite, 'sprite_type') and sprite.sprite_type == 'enemy']
        for enemy in enemy_sprites:
            enemy.enemy_update(player)
            if not enemy.vulnerable:
                ui.damage_display(full_weapon_damage, enemy.rect.midtop - self.offset)
            if enemy.health <= 0:
                self.slimes_killed += 1
                self.enemy_death = True
                self.enemy_pos = enemy.rect.center
                ui.damage_display(full_weapon_damage, self.enemy_pos - self.offset)
                enemy.kill()

            # pygame.draw.rect(screen, (255, 0, 0), enemy.hitbox, 1)
            # enemy collision
            for enemy2 in enemy_sprites:
                if enemy == enemy2:
                    continue
                if enemy2.hitbox.colliderect(enemy.hitbox):
                    enemy_vec = pygame.math.Vector2(enemy.hitbox.center)
                    enemy2_vec = pygame.math.Vector2(enemy2.hitbox.center)
                    distance = (enemy2_vec - enemy_vec)
                    enemy.hitbox.center -= distance / 50
                    enemy2.hitbox.center += distance / 50

    def item_update(self, player):
        exp_sprites = [sprite for sprite in self.sprites() if hasattr(sprite, 'sprite_type') and sprite.sprite_type == 'exp']
        for exp in exp_sprites:
            exp.exp_update(player)

        health_sprites = [sprite for sprite in self.sprites() if
                       hasattr(sprite, 'sprite_type') and sprite.sprite_type == 'health']
        for health in health_sprites:
            health.health_update(player)

    def weapon_update(self, player, active_attacks):
        player_weapons = [sprite for sprite in self.sprites() if
                          hasattr(sprite, 'sprite_type') and sprite.sprite_type == 'weapon']
        # for weapon in self.upgrade.active_weapons:
        for weapon in player_weapons:
            if hasattr(weapon, 'weapon_update'):
                weapon.weapon_update(player)












