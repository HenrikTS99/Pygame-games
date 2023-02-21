import pygame
import os

width, height =800, 600

FPS = 60

GScreen = pygame.display.set_mode((width, height))
pygame.display.set_caption('GoofTube')

pygame.init()
pygame.mixer.music.load('resources/despacito.mp3')
pygame.mixer.music.play(1)


Picture = pygame.image.load(os.path.join('resources/dwgigglevikingyellow3.png'))

SONG = os.path.join(os.getcwd(), 'resources/takemyheart.wav')
def draw_fn():
    GScreen.fill((255, 186, 222))
    GScreen.blit(Picture, (350, 250))
    pygame.display.update()

def main():
    """pygame.mixer.music.load(SONG)
    pygame.mixer.music.play(1)"""

    run = True
    clock = pygame.time.Clock()
    while run:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            draw_fn()



if __name__ == '__main__':
    main()
