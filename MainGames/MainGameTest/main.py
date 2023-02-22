import pygame, sys
from cfg import *
from level import Level
from intro import Intro
from intro import GameOver
from debug import debug


class Game:
    def __init__(self):
        self.state = 'main_game'

        pygame.init()
        self.screen = pygame.display.set_mode((infoObject.current_w, infoObject.current_h))
        pygame.display.set_caption('SlimeSlayer')
        self.clock = pygame.time.Clock()

        self.level = Level()
        self.intro = Intro()
        self.game_over = GameOver()

    def menu(self):

        self.intro.run()
        pos = pygame.mouse.get_pos()
        for button in [self.intro.ButtonPlay, self.intro.ButtonQuit]:
            button.update(pos)

        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                pygame.quit()
                sys.exit()


            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.intro.ButtonPlay.isOver(pos):
                    self.state = 'main_game'

                if self.intro.ButtonQuit.isOver(pos):
                    pygame.quit()
                    sys.exit()

    def main_game(self):
        self.level.run()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.state = 'menu'

            if event.type == pygame.KEYDOWN and event.key == pygame.K_m:
                self.level.upgrade_menu()


        if self.level.game_over:
            self.state = 'game_over'

    def gameover(self):
        self.game_over.run(self.level.camera_group.slimes_killed)
        pos = pygame.mouse.get_pos()
        for button in [self.game_over.ButtonRetry, self.game_over.ButtonMenu]:
            button.update(pos)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.game_over.ButtonRetry.isOver(pos):
                    print('clicked Play')
                    self.state = 'main_game'
                    self.level.reset()

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE\
                    or (event.type == pygame.MOUSEBUTTONDOWN and self.game_over.ButtonMenu.isOver(pos)):
                self.state = 'menu'
                self.level.reset()

    def state_manager(self):
        if self.state == 'menu':
            self.menu()
        if self.state == 'main_game':
            self.main_game()
        if self.state == 'game_over':
            self.gameover()


if __name__ == '__main__':
    game = Game()
    while True:
        game.state_manager()
        game.clock.tick(FPS)
        pygame.display.update()
        debug(game.state, 100, 500)
