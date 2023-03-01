import pygame
from cfg import *
from ui import *
import random
from Weapons import *

class Upgrade:
    def __init__(self, player, active_attacks):

        #general setup
        self.player = player
        self.bg_rect = pygame.Rect(infoObject.current_w//2-500, infoObject.current_h//2-200, 1000, 400)
        self.upgrade_rect = pygame.Rect(0, 0, 250, 250)
        self.upgrade_rect.center = self.bg_rect.center
        self.UpgradeButton = button('black', (255, 255, 255), infoObject.current_w//2-125, infoObject.current_h//2-125, 250, 250, 'upgrade')
        #self.UpgradeButton.center = self.bg_rect.center
        self.upgrade_choises = 3 # 3
        self.font = pygame.font.SysFont('comicsans', 30)
        self.upgraded = False
        self.spacebar_down = True
        self.active_attacks = active_attacks

        self.attribute_names = list(player.stats.keys()) + list(weapon_data.keys())
        self.attribute_nr = len(self.attribute_names)
        self.max_values = list(player.max_stats.values()) # create list for weapon max values..

        #selection system
        self.random_list = random.sample(range(0, self.attribute_nr), 3)
        self.selection_index = 0
        self.selection_time = pygame.time.get_ticks()
        self.can_move = False
        print(self.random_list)

        # item
        self.height = 250
        self.width = 250
        self.create_items()

    def input(self):
        keys = pygame.key.get_pressed()
        if not keys[pygame.K_SPACE]:
            self.spacebar_down = False

        if self.can_move and not self.spacebar_down:
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                self.selection_index += 1
                self.can_move = False
                self.selection_time = pygame.time.get_ticks()

            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                self.selection_index -= 1
                self.can_move = False
                self.selection_time = pygame.time.get_ticks()

            if (keys[pygame.K_SPACE] or keys[pygame.K_RETURN] or pygame.mouse.get_pressed()[0]) and self.selection_index in range(0,3):
                self.can_move = False
                self.selection_time = pygame.time.get_ticks()
                self.item_list[self.selection_index].trigger(self.player)
                self.attribute_nr = len(self.attribute_names)
                self.random_list = random.sample(range(0, self.attribute_nr), 3)
                self.create_items()
                self.upgraded = True
                self.spacebar_down = True


        if self.selection_index == 3:
            self.selection_index = 0
        if self.selection_index == -1:
            self.selection_index = 2

    def selection_cooldown(self):
        if not self.can_move:
            current_time = pygame.time.get_ticks()
            if current_time - self.selection_time >= 300:
                self.can_move = True

    def create_items(self):
        self.item_list = []
        for item, index in enumerate(range(self.upgrade_choises)):

            increment = infoObject.current_w // 5
            left = (item * increment) + (increment - self.width) // 2

            top = infoObject.current_h // 2 - self.height//2

            item = Item(left+385, top, self.width, self.height, index, self.font, self.player,
                        self.random_list, self.attribute_nr, self.attribute_names, self.active_attacks)
            self.item_list.append(item)

    def display(self):
        pos = pygame.mouse.get_pos()
        for index, item in enumerate(self.item_list):
            #random = randint(1,3)
            #get attributes
            name = self.attribute_names[self.random_list[index]]
            max_value = None # self.max_values[self.random_list[index]]

            item.display(self.selection_index, name, max_value)

            if item.is_over(pos):
                self.selection_index = index

    def update(self):

        self.display()
        self.input()
        self.selection_cooldown()

        #self.UpgradeButton.update(pos, (0, 255, 0))


class Item:
    def __init__(self, x, y, width, height, index, font, player, random_list, attribute_nr, attribute_names, active_attacks):
        self.player = player
        self.random_list = random_list
        self.rect = pygame.Rect(x, y, width, height)
        self.x = x
        self.y = y
        self.height = height
        self.width = width
        self.index = index
        self.font = font

        self.attribute_nr = attribute_nr
        self.attribute_names = attribute_names
        self.max_values = list(player.max_stats.values())
        self.active_attacks = active_attacks

        # upgrade img
        self.pu_speed_img = pygame.image.load(r'resources\puspeed.png').convert_alpha()
        self.pu_speed_img = pygame.transform.scale(self.pu_speed_img, (389 // 2, 283 // 2))

        self.pu_attack_img = pygame.image.load(r'resources\puattackup.png').convert_alpha()
        self.pu_attack_img = pygame.transform.scale(self.pu_attack_img, (159 // 2, 282 // 2))

        self.pu_pickup_range_img = pygame.image.load(r'resources\pupickuprange.png').convert_alpha()
        self.pu_pickup_range_img = pygame.transform.scale(self.pu_pickup_range_img, (332 // 2, 298 // 2))

        self.pu_health_img = pygame.image.load(r'resources\puhealthup.png').convert_alpha()
        self.pu_health_img = pygame.transform.scale(self.pu_health_img, (314 // 2, 284 // 2))
        self.image = None
        self.pu_fireball_img = pygame.image.load(weapon_data['Fireball']['graphic']).convert_alpha()
        self.pu_fireball_img = pygame.transform.scale(self.pu_fireball_img, (314 // 2, 284 // 2))

        self.pu_knife_img = pygame.image.load(weapon_data['Knife']['graphic']).convert_alpha()
        self.pu_knife_img = pygame.transform.scale(self.pu_knife_img, (258 // 5, 716 // 5))



    def is_over(self, pos):
        if self.x < pos[0] < self.x + self.width:
            if self.y < pos[1] < self.y + self.height:
                return True
        return False

    def display_names(self, name, selected):
        color = TEXT_COLOR_SELECTED if selected else TEXT_COLOR

        if name == 'speed':
            self.image = self.pu_speed_img
            desc_text = '+1'

        if name == 'attack':
            self.image = self.pu_attack_img
            desc_text = '+1'

        if name == 'health':
            self.image = self.pu_health_img
            desc_text = '+10'

        if name == 'pickup_range':
            self.image = self.pu_pickup_range_img
            name = 'pickup range'
            desc_text = '+ 30%'

        if name == 'attack_cooldown':
            self.image = self.pu_attack_img
            name = 'weapon cooldown'
            desc_text = '-50'

        if name == 'Knife':
            self.image = self.pu_knife_img
            desc_text = self.weapon_upgrade_desc(name)

        if name == 'Fireball':
            self.image = self.pu_fireball_img
            desc_text = self.weapon_upgrade_desc(name)


        title_surf = self.font.render(name, True, color)
        title_rect = title_surf.get_rect(midtop = self.rect.midtop + pygame.math.Vector2(0, 10))
        screen.blit(title_surf, title_rect)

        # description
        text_surf = self.font.render(desc_text, True, color)
        text_rect = text_surf.get_rect(center=self.rect.center + pygame.math.Vector2(0, 90))
        screen.blit(text_surf, text_rect)

        # image

        self.image_rect = self.image.get_rect(center =(self.x + self.width//2, self.y + self.height//2))
        screen.blit(self.image, self.image_rect)

    def weapon_upgrade_desc(self, weapon_name):
        if weapon_name == 'Knife':
            if Knife not in self.active_attacks:
                desc_text = 'Throwing Knife'
            else:
                if weapon_data[weapon_name]['upgrade_tier'] == 0:
                    desc_text = 'speed + 30%'
                elif weapon_data[weapon_name]['upgrade_tier'] == 1:
                    desc_text = 'duration + 30%'
                elif weapon_data[weapon_name]['upgrade_tier'] == 2:
                    desc_text = 'cooldown - 50%'
                elif weapon_data[weapon_name]['upgrade_tier'] == 3:
                    desc_text = 'damage + 30%'
                elif weapon_data[weapon_name]['upgrade_tier'] == 4:
                    desc_text = 'double knife!'
                else:
                    desc_text = 'max'
            return desc_text
        if weapon_name == 'Fireball':
            if Fireball not in self.active_attacks:
                desc_text = 'A circling fireball'
            else:
                if weapon_data[weapon_name]['upgrade_tier'] == 0:
                    desc_text = 'cooldown - 30%'
                elif weapon_data[weapon_name]['upgrade_tier'] == 1:
                    desc_text = 'damage + 30%'
                elif weapon_data[weapon_name]['upgrade_tier'] == 2:
                    desc_text = 'Duration + 50%'
                elif weapon_data[weapon_name]['upgrade_tier'] == 3:
                    desc_text = 'speed + 30%'
                elif weapon_data[weapon_name]['upgrade_tier'] == 4:
                    desc_text = 'never despawn!'
                else:
                    desc_text = 'max'
            return desc_text



    def trigger(self, player):
        print('test')
        print(self.index)
        print(self.attribute_names)
        upgrade_attribute = self.attribute_names[self.random_list[self.index]]
        if upgrade_attribute == 'health':
            player.stats[upgrade_attribute] += 10
            player.health += 10

        elif upgrade_attribute == 'attack_cooldown':
            player.stats[upgrade_attribute] -= 50

        elif upgrade_attribute == 'pickup_range':
            player.stats[upgrade_attribute] = int(player.stats[upgrade_attribute] * 1.3)

        elif upgrade_attribute == 'Knife':
            if Knife not in self.active_attacks:
                # self.active_weapons.append(upgrade_attribute)
                self.active_attacks.append(Knife)
                print('FAIL')
            else:
                weapon_data[upgrade_attribute]['upgrade_tier'] += 1
                self.upgrade_tier(upgrade_attribute)

        elif upgrade_attribute == 'Fireball':
            if Fireball not in self.active_attacks:
                self.active_attacks.append(Fireball)
            else:
                weapon_data[upgrade_attribute]['upgrade_tier'] += 1
                self.upgrade_tier(upgrade_attribute)
        else:
            player.stats[upgrade_attribute] += 1

    def upgrade_tier(self, upgrade_attribute):
        if upgrade_attribute == 'Knife':
            if weapon_data[upgrade_attribute]['upgrade_tier'] == 1:
                weapon_data[upgrade_attribute]['speed'] *= 1.3

            elif weapon_data[upgrade_attribute]['upgrade_tier'] == 2:
                weapon_data[upgrade_attribute]['time_alive'] *= 1.3

            elif weapon_data[upgrade_attribute]['upgrade_tier'] == 3:
                weapon_data[upgrade_attribute]['cooldown'] *= 0.5

            elif weapon_data[upgrade_attribute]['upgrade_tier'] == 4:
                weapon_data[upgrade_attribute]['damage'] *= 1.3

            elif weapon_data[upgrade_attribute]['upgrade_tier'] == 5:
                self.attribute_names.remove(upgrade_attribute)

        elif upgrade_attribute == 'Fireball':
            if weapon_data[upgrade_attribute]['upgrade_tier'] == 1:
                weapon_data[upgrade_attribute]['cooldown'] *= 0.7

            elif weapon_data[upgrade_attribute]['upgrade_tier'] == 2:
                weapon_data[upgrade_attribute]['damage'] *= 1.3

            elif weapon_data[upgrade_attribute]['upgrade_tier'] == 3:
                weapon_data[upgrade_attribute]['time_alive'] *= 1.5

            elif weapon_data[upgrade_attribute]['upgrade_tier'] == 4:
                weapon_data[upgrade_attribute]['speed'] *= 1.3

            elif weapon_data[upgrade_attribute]['upgrade_tier'] == 5:
                weapon_data[upgrade_attribute]['time_alive'] = 10000
                self.attribute_names.remove('Fireball')

    #def display_description(self, name):

    def display(self, selection_num, name, value):
        if self.index == selection_num:
            color = UPGRADE_BG_COLOR_SELECTED
        else:
            color = UI_BG_COLOR
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, UI_BORDER_COLOR, self.rect,4)
        self.display_names(name, self.index == selection_num)


