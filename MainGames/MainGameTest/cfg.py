import pygame, sys

pygame.init()
infoObject = pygame.display.Info()
screen = pygame.display.set_mode((infoObject.current_w, infoObject.current_h))
FPS = 60



#ui
BAR_HEIGHT = 30
HEALTH_BAR_WIDTH = 240
EXP_BAR_WIDTH = 700
UI_FONT = pygame.font.SysFont('comicsans', 30, True, True)
UI_FONT_SIZE = 18


# general colors
WATER_COLOR = '#71ddee'
UI_BG_COLOR = '#222222'
UI_BORDER_COLOR = '#111111'
TEXT_COLOR = '#EEEEEE'

# upgrade menu
TEXT_COLOR_SELECTED = '#111111'
UPGRADE_BG_COLOR_SELECTED = '#EEEEEE'


#ui colors
HEALTH_COLOR = 'red'
UI_BORDER_COLOR_ACTIVE = 'gold'

weapon_data = {'Knife': {'cooldown': 500, 'time_alive': 500, 'damage': 5, 'speed': 15, 'upgrade_tier': 0, 'graphic': 'resources\weapon_test.png'},
               'Fireball': {'cooldown': 2000, 'time_alive': 4000, 'damage': 7, 'speed': 0.01, 'upgrade_tier': 0, 'graphic': r'resources\fireball.png'}}

slime_data = {'GreenSlime': {'health': 10, 'speed': 3, 'attack_damage': 5, 'resistance': 3, 'graphic': r'resources/greenslime.png'},
              'MushroomSlime': {'health': 25, 'speed': 2.5, 'attack_damage': 7, 'resistance': 1, 'graphic': r'resources/slimemushroom.png'}}