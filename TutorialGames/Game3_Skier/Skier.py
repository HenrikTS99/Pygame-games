import cfg
import sys
import pygame
import random


class SkierClass(pygame.sprite.Sprite):
    def __init__ (self):
        pygame.sprite.Sprite.__init__(self)

        self.direction = 0
        self.imagepaths = cfg.SKIER_IMAGE_PATHS[:-1]
        self.image = pygame.image.load(self.imagepaths[self.direction])
        self.rect = self.image.get_rect()
        self.rect.center = [640, 100]
        self.speed = [self.direction, 6-abs(self.direction)*2]

    def turn(self, num):
        self.direction += num
        self.direction = max(-2, self.direction)
        self.direction = min(2, self.direction)

        center = self.rect.center
        self.image = pygame.image.load(self.imagepaths[self.direction])
        self.rect = self.image.get_rect()
        self.rect.center = center
        self.speed = [self.direction, 6-abs(self.direction)*2]
        return self.speed

    def move(self):
        self.rect.centerx += self.speed[0]
        self.rect.centerx = max(20, self.rect.centerx)
        self.rect.centerx = min(1260, self.rect.centerx)

    def setFall(self):
        self.image = pygame.image.load(cfg.SKIER_IMAGE_PATHS[-1])

    def setFoward(self):
        self. direction = 0
        self.image = pygame.image.load(self.imagepaths[self.direction])


class ObstacleClass(pygame.sprite.Sprite):
    def __init__(self, img_path, location, attribute):
        pygame.sprite.Sprite.__init__(self)
        self.img_path = img_path
        self.image = pygame.image.load(self.img_path)
        self.location = location
        self.rect = self.image.get_rect()
        self.rect.center = self.location
        self.attribute = attribute
        self.passed = False

    def move(self, num):
        self.rect.centery = self.location[1] - num


def createObstacles(s, e, num=20):
    obstacles = pygame.sprite.Group()
    locations = []

    for i in range(num):
        row = random.randint(s, e)
        col = random.randint(0, 9)
        location = [col*128+20, row*72+20]
        if location not in locations:
            locations.append(location)
            attribute = random.choice(list(cfg.OBSTACLE_PATHS.keys()))
            img_path = cfg.OBSTACLE_PATHS[attribute]
            obstacle = ObstacleClass(img_path, location, attribute)
            obstacles.add(obstacle)
    return obstacles

def addObstacles(obstacles0, obstacles1):
    obstacles = pygame.sprite.Group()
    for obstacle in obstacles0:
        obstacles.add(obstacle)
    for obstacle in obstacles1:
        obstacles.add(obstacle)
    return obstacles


def ShowStartInterface(screen, screensize):
    screen.fill((255,255,255))
    tfont = pygame.font.Font(cfg.FONTPATH, screensize[0]//6)
    cfont = pygame.font.Font(cfg.FONTPATH, screensize[0]//20)
    title = tfont.render(u'Skier Game', True, (255, 0, 0))
    content = cfont.render(u'Press any key to START', True, (0, 0, 255))
    trect = title.get_rect()
    trect.midtop = (screensize[0]/2, screensize[1]/5)
    crect = content.get_rect()
    crect.midtop = (screensize[0]/2, screensize[1]/2)
    screen.blit(title, trect)
    screen.blit(content, crect)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                return
        pygame.display.update()


def showScore(screen, score, pos=(10, 10)):
    font = pygame.font.Font(cfg.FONTPATH, 30)
    score_text = font.render('Score: %s' % score, True, (0, 0, 0))
    screen.blit(score_text, pos)

def updateFrame(screen, obstacles, skier, score):
    screen.fill((255,255,255))
    obstacles.draw(screen)
    screen.blit(skier.image, skier.rect)
    showScore(screen, score)
    pygame.display.update()


def main():

    pygame.init()
    pygame.mixer.init()
    pygame.mixer.music.load(cfg.BGMPATH)
    pygame.mixer.music.set_volume(0.1)
    pygame.mixer.music.play(2)

    screen = pygame.display.set_mode(cfg.SCREENSIZE)
    pygame.display.set_caption('Skier Game')

    ShowStartInterface(screen, cfg.SCREENSIZE)

    skier = SkierClass()
    obstacle0 = createObstacles(20, 29)
    obstacle1 = createObstacles(10, 19)
    obstacleFlag = 0
    obstacles = addObstacles(obstacle0, obstacle1)

    clock = pygame.time.Clock()
    distance = 0
    score = 0
    speed = [0, 6]

    while True:

        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    speed = skier.turn(-1)
                elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    speed = skier.turn(1)
        skier.move()
        distance += speed[1]
        if distance >= 720 and obstacleFlag == 0:
            obstacleFlag = 1
            obstacle0 = createObstacles(20, 29)
            obstacles = addObstacles(obstacle0, obstacle1)
        if distance >= 1440 and obstacleFlag == 1:
            obstacleFlag = 0
            distance -= 1440
            for obstacle in obstacle0:
                obstacle.location[1] = obstacle.location[1] - 1440
            obstacle1 = createObstacles(10, 19)
            obstacles = addObstacles(obstacle0, obstacle1)

        for obstacle in obstacles:
            obstacle.move(distance)

        obstaclesHit = pygame.sprite.spritecollide(skier, obstacles, False)

        if obstaclesHit:
            if obstaclesHit[0].attribute =='tree' and not obstaclesHit[0].passed:
                score -=50
                skier.setFall()
                updateFrame(screen, obstacles, skier, score)
                pygame.time.delay(1000)
                skier.setFoward()
                speed = [0, 6]
                obstaclesHit[0].passed = True
            elif obstaclesHit[0].attribute == 'flag' and not obstaclesHit[0].passed:
                score +=10
                obstacles.remove(obstaclesHit[0])

        updateFrame(screen, obstacles, skier, score)
        clock.tick(cfg.FPS)





if __name__ == '__main__':
    main()































