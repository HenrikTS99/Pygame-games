import pygame
from cfg import *
from debug import debug
from ui import *



class Intro:
    def __init__(self):
        self.intro_bg = pygame.image.load(r'resources\titelscreen.png')
        #self.intro_bg = pygame.transform.scale(self.intro_bg, (2000 // 1.03, 1500 // 1.03))
        self.ButtonPlay = button('black', (0, 200, 0), infoObject.current_w//2-90, infoObject.current_h//2 - 100, 180, 100, 'Play')
        self.ButtonQuit = button('black', (255, 0, 0), infoObject.current_w // 2 - 90, infoObject.current_h // 2 + 50, 180, 100, 'Quit')



    def run(self):
        screen.blit(self.intro_bg, (0, 0))


class GameOver:
    def __init__(self):
        self.image = pygame.image.load(r'resources\smitthy.png')
        self.image = pygame.transform.scale(self.image, (2000 // 1.03, 1500 // 1.03))
        #self.font = UI_FONT
        self.ButtonRetry = button('white', (0, 200, 0), 300, 300, 180, 100, 'Retry')
        self.ButtonMenu = button('white', (255, 0, 0), 300, 800, 180, 100, 'Main Menu')
        self.font = pygame.font.SysFont('comicsans', 20)

    def draw_text(self, text, text_col, x, y):
        text_img = self.font.render(text, False, text_col)
        text_rect = text_img.get_rect(center=(x, y))
        screen.blit(text_img, text_rect)


    def run(self, slimes_killed):
        screen.blit(self.image, (0, 0))
        self.draw_text("Slime's Slain: " + str(slimes_killed), 'white', 300, 500)






