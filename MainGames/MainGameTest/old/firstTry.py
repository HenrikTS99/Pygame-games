import pygame
import sys


pygame.init()
infoObject = pygame.display.Info()
screen = pygame.display.set_mode((infoObject.current_w, infoObject.current_h))
FPS = 60

slime = pygame.image.load(r'../resources/greenslime.png')
slime = pygame.transform.scale(slime, ((480//5, 330//5)))
player_img = pygame.image.load(r'../resources/player_test_small.png')
player_img = pygame.transform.scale(player_img, ((200//2, 460//2)))
player_img_flipped = pygame.transform.flip(player_img, True, False)
background = pygame.image.load(r'../resources/background.png')
background = pygame.transform.scale(background, ((5000/1.4, 4000/1.4)))

bg_size = background.get_size()
bg_x = (bg_size[0] -infoObject.current_w // 2)
bg_y = (bg_size[1] -infoObject.current_h // 2)

clock = pygame.time.Clock()


class player(object):
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.flip = False
        #self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        self.rect = player_img.get_rect(center = (self.x, self.y))
        self.hitbox = self.rect

player = player(infoObject.current_w/2, infoObject.current_h/2, 200//2, 460//2)
while True:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        bg_x -= 10
        player.flip = True
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        bg_x += 10
        player.flip = False
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        bg_y -= 10
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        bg_y += 10

    if player.flip == True:
        screen.blit(player_img, player.rect)
    else:
        screen.blit(player_img_flipped, player.rect)
    print(bg_size[0])
    print(infoObject.current_w)
    print(bg_x)
    bg_x = max(0, min(bg_size[0] - infoObject.current_w, bg_x))
    bg_y = max(0, min(bg_size[1] - infoObject.current_h, bg_y))
    pygame.display.update()
    screen.blit(background, (-bg_x, -bg_y))
    screen.blit(slime, (-bg_x+1000, -bg_y+1000))
    pygame.draw.rect(screen, (255, 0, 0), player.hitbox, 2)


