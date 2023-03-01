import pygame
from cfg import *

class UI:
    def __init__(self):

        # general
        self.display_surface = screen
        #self.font = pygame.font.Font(UI_FONT, UI_FONT_SIZE)
        self.font = UI_FONT

        # bar setup
        self.health_bar_rect = pygame.Rect(10, 10, HEALTH_BAR_WIDTH, BAR_HEIGHT)
        self.exp_bar_rect = pygame.Rect((infoObject.current_w//2-EXP_BAR_WIDTH//2), 10, EXP_BAR_WIDTH, BAR_HEIGHT)

    def show_bar(self, current, max_amount, bg_rect, color, x):
        # draw bg
        pygame.draw.rect(self.display_surface, UI_BG_COLOR, bg_rect)

        # converting stat to pixel
        ratio = current / max_amount
        current_width = bg_rect.width * ratio
        current_rect = bg_rect.copy()
        current_rect.width = current_width
        # drawing the bar
        pygame.draw.rect(self.display_surface, color, current_rect)
        pygame.draw.rect(self.display_surface, UI_BORDER_COLOR, bg_rect, 3)

        text = self.font.render('{} / {}'.format(current, max_amount), False, TEXT_COLOR)
        text_rect = bg_rect.copy()
        text_rect.x += x
        text_rect.y -= 10
        self.display_surface.blit(text, text_rect.topleft)


    def show_num(self, current, max_amount):
        text = self.font.render('{} / {}'.format(current, max_amount), False, TEXT_COLOR)
        text_rect = self.health_bar_rect.copy()
        text_rect.x += 45
        text_rect.y -= 10
        self.display_surface.blit(text, text_rect.topleft)

    def show_level(self, level):
        font = pygame.font.SysFont('comicsans', 40)
        text = font.render('Lvl {}'.format(level), False, 'black')
        text_rect = text.get_rect(center = (infoObject.current_w - 50, 20))
        self.display_surface.blit(text, text_rect)

    def show_exp(self, exp):
        text_surf = self.font.render(str(int(exp)), False, TEXT_COLOR)
        x = infoObject.current_w - 40
        y = infoObject.current_h - 20
        text_rect = text_surf.get_rect(bottomright = (x, y))

        pygame.draw.rect(self.display_surface, UI_BG_COLOR, text_rect.inflate(40, 10))
        self.display_surface.blit(text_surf, text_rect)
        pygame.draw.rect(self.display_surface, UI_BORDER_COLOR, text_rect.inflate(40, 10), 3)

    def show_stats(self, player, active_attacks):
        font = pygame.font.SysFont('comicsans', 20)
        x = 1650
        y = infoObject.current_h // 16
        # bg
        bg_rect = pygame.Rect(x, y, 200, 400)
        pygame.draw.rect(self.display_surface, UI_BG_COLOR, bg_rect.inflate(40, 10))
        pygame.draw.rect(self.display_surface, UI_BORDER_COLOR, bg_rect.inflate(40, 10), 3)

        stats = ['Max HP: {}'.format(player.stats['health']), 'Damage: {}'.format(player.stats['attack']),
                 'Speed: {}'.format(player.stats['speed']),
                 'Attack Cooldown: {}'.format(player.stats['attack_cooldown']),
                 'Pickup Range: {}'.format(player.stats['pickup_range']), '', 'Active Weapons:',
                 str(active_attacks[0]).split('.')[-1][:-2] + '    tier: {}/5'.format(weapon_data[str(active_attacks[0]).split('.')[-1][:-2]]['upgrade_tier'])]

        if len(active_attacks) == 2:
            weapon_name = str(active_attacks[1]).split('.')[-1][:-2]
            stats.append('{}   tier: {}/5'.format(weapon_name, weapon_data[weapon_name]['upgrade_tier']))

        label = []
        for index in range(len(stats)):
            label.append(font.render(str(stats[index]), True, TEXT_COLOR))

        for line in range(len(label)):
            screen.blit(label[line], (x, y+(line*20)+(15*line)))


    def damage_display(self, damage_num, pos):
        text = self.font.render(str(int(damage_num)), False, 'red')
        screen.blit(text, pos)

    def display(self, player, level):
        self.show_bar(player.health, player.stats['health'], self.health_bar_rect, HEALTH_COLOR, 50)
        self.show_bar(player.exp, player.max_xp, self.exp_bar_rect, 'green', infoObject.current_w//2-EXP_BAR_WIDTH)
        self.show_exp(player.exp)
        #self.show_hp_num(player.health, player.stats['health'])
        self.show_level(level)

class button():
    def __init__(self, color, colorOver, x, y, width, height, text=''):
        self.color = color
        self.colorOver = colorOver
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text = text
        self.buttonPress = False
        self.font = pygame.font.SysFont('comicsans', 70)
        self.write = text
        self.text = self.font.render(self.write, False, self.color)

    def draw(self, outline=None):
        if outline:
            pygame.draw.rect(screen, outline, (self.x-2, self.y-2, self.width+4, self.height+4), 1)

        #pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height), 0)
        if self.text != '':
            screen.blit(self.text, (self.x + (self.width/2 - self.text.get_width()/2), self.y + (self.height/2 - self.text.get_height()/2)))

    def isOver(self, pos):
        if self.x < pos[0] < self.x + self.width:
            if self.y < pos[1] < self.y + self.height:
                self.text = self.font.render(self.write, False, self.colorOver)
                return True
        self.text = self.font.render(self.write, False, self.color)
        return False

    def update(self, pos, outline=None):
        self.draw(outline)
        self.isOver(pos)
