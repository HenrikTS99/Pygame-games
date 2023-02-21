import pygame
pygame.init()

walkRight = [pygame.image.load('Resources\R1.png'), pygame.image.load('Resources\R2.png'),
             pygame.image.load('Resources\R3.png'), pygame.image.load('Resources\R4.png'),
             pygame.image.load('Resources\R5.png'), pygame.image.load('Resources\R6.png'),
             pygame.image.load('Resources\R7.png'), pygame.image.load('Resources\R8.png'),
             pygame.image.load('Resources\R9.png')]
walkLeft = [pygame.image.load('Resources\L1.png'), pygame.image.load('Resources\L2.png'),
            pygame.image.load('Resources\L3.png'), pygame.image.load('Resources\L4.png'),
            pygame.image.load('Resources\L5.png'), pygame.image.load('Resources\L6.png'),
            pygame.image.load('Resources\L7.png'), pygame.image.load('Resources\L8.png'),
            pygame.image.load('Resources\L9.png')]
bg = pygame.image.load('Resources\BG.jpg')
char = pygame.image.load('Resources\standing.png')

screenWidth = 800
screenHeight = 480
screen = pygame.display.set_mode((screenWidth, screenHeight))

pygame.display.set_caption('Basic movement and key presses')

clock = pygame.time.Clock()

bulletSound = pygame.mixer.Sound('Resources\Game_bullet.mp3')
hitSound = pygame.mixer.Sound('Resources\Game_hit.mp3')
music = pygame.mixer.music.load('Resources\music.mp3')
pygame.mixer.music.set_volume(.01)
pygame.mixer.music.play(2)

score = 0

class player(object):
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.vel = 5
        self.isJump = False
        self.jumpCount = 10
        self.left = False
        self.right = True
        self.walkCount = 0
        self.standing = True
        self.hitbox = (self.x + 20, self.y+10, 28, 55)
        #self.rect = pygame.Rect(self.x, self.y, 28, 55)

    def draw(self, screen):
        if self.walkCount + 1 >= 27:
            self.walkCount = 0

        if not self.standing:
            if self.left:
                screen.blit(walkLeft[self.walkCount // 3], (self.x, self.y))
                self.walkCount += 1
            elif self.right:
                screen.blit(walkRight[self.walkCount // 3], (self.x, self.y))
                self.walkCount += 1
        else:
            if self.right:
                screen.blit(walkRight[0], (self.x, self.y))
            else:
                screen.blit(walkLeft[0], (self.x, self.y))
        pygame.draw.rect(screen, (255, 0, 0), self.hitbox, 2)
        #pygame.draw.rect(screen, (255, 0, 0), self.rect, 2)
        self.hitbox = (self.x + 20, self.y+10, 28, 55)

    def playerHit(self):
        self.isJump = False
        self.jumpCount = 10
        self.x = 60
        self.y = 410
        self.walkCount = 0
        font1 = pygame.font.SysFont('comicsans', 100,)
        text = font1.render('-5', True, (255,0,0))
        screen.blit(text, (screenWidth/2 - (text.get_width()/2), screenHeight/2))
        pygame.display.update()
        i = 0
        while i < 100:
            pygame.time.delay(10)
            i += 1
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    i = 301
                    pygame.quit()
        print('Player hit')


class projectile(object):
    def __init__(self, x, y, radius, color, facing):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
        self.facing = facing
        self.vel = 8 * facing

    def draw(self,screen):
        pygame.draw.circle(screen, self.color, (self.x,self.y), self.radius)


class enemy(object):
    walkRight = [pygame.image.load('Resources\R1E.png'), pygame.image.load('Resources\R2E.png'), pygame.image.load('Resources\R3E.png'),
                 pygame.image.load('Resources\R4E.png'), pygame.image.load('Resources\R5E.png'), pygame.image.load('Resources\R6E.png'),
                 pygame.image.load('Resources\R7E.png'), pygame.image.load('Resources\R8E.png'), pygame.image.load('Resources\R9E.png'),
                 pygame.image.load('Resources\R10E.png'), pygame.image.load('Resources\R11E.png')]
    walkLeft = [pygame.image.load('Resources\L1E.png'), pygame.image.load('Resources\L2E.png'), pygame.image.load('Resources\L3E.png'),
                pygame.image.load('Resources\L4E.png'), pygame.image.load('Resources\L5E.png'), pygame.image.load('Resources\L6E.png'),
                pygame.image.load('Resources\L7E.png'), pygame.image.load('Resources\L8E.png'), pygame.image.load('Resources\L9E.png'),
                pygame.image.load('Resources\L10E.png'), pygame.image.load('Resources\L11E.png')]

    def __init__(self, x, y, width, height, end):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.end = end
        self.path = [self.x, self.end]
        self.walkCount = 0
        self.vel = 3
        self.hitbox = (self.x + 20, self.y, 28, 60)
        #self.rect = pygame.Rect(self.x, self.y, 28, 60)
        self.health = 10
        self.visible = True

    def draw(self, screen):
        self.move()
        if self.visible:
            if self.vel > 0:
                screen.blit(self.walkRight[(self.walkCount // 3) % 11], (self.x, self.y))
            else:
                screen.blit(self.walkLeft[(self.walkCount // 3) % 11], (self.x, self.y))
            self.walkCount += 1

            pygame.draw.rect(screen, (255,0,0), (self.hitbox[0], self.hitbox[1] - 20, 50, 10))
            pygame.draw.rect(screen, (0, 128, 0), (self.hitbox[0], self.hitbox[1] - 20, 50 -(5 * (10 - self.health)), 10))
            #pygame.draw.rect(screen, (255,0,0), self.hitbox,2)
            self.hitbox = (self.x + 18, self.y, 28, 60)



    def move(self):
            if (self.x + self.vel) > self.path[1] or (self.x + self.vel) < self.path[0]:
                self.vel = self.vel * -1
                self.walkCount = 0
            else:
                self.x += self.vel

    def hit(self):
        if self.health > 1:
            self.health -= 1
        else:
            self.visible = False
        print('hit')

def redrawGameWindow():

    screen.blit(bg, (0, 0))
    text = font.render('Score: ' + str(score), True, (0,0,0))
    screen.blit(text, (630, 10))
    pygame.draw.circle(screen, 'green', (100,100), 20)
    player.draw(screen)
    goblin.draw(screen)
    for bullet in bullets:
        bullet.draw(screen)

    pygame.display.update()

#main
font = pygame.font.SysFont('comicsans', 30, True, True)
player = player(300, 410, 64, 64)
bullets = []
shootLoop = 0
goblin = enemy(100, 415, 64, 64, 500)
run = True
while run:
    clock.tick(27)
    if shootLoop > 0:
        shootLoop += 1
        if shootLoop > 6:
            shootLoop = 0

    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            run = False

    for bullet in bullets:
        if bullet.y - bullet.radius < goblin.hitbox[1] + goblin.hitbox[3] and bullet.y + bullet.radius > goblin.hitbox[1] and goblin.visible:
            if bullet.x +bullet.radius > goblin.hitbox[0] and bullet.x - bullet.radius < goblin.hitbox[0] + goblin.hitbox[2]:
                hitSound.play()
                goblin.hit()
                score += 1
                bullets.pop(bullets.index(bullet))

        if 800 > bullet.x > 0:
            bullet.x += bullet.vel
        else:
            bullets.pop(bullets.index(bullet))

    keys = pygame.key.get_pressed()

    if keys[pygame.K_SPACE] and shootLoop == 0:
        if player.left:
            facing = -1
        else:
            facing = 1

        if len(bullets) < 5:
            bulletSound.play()
            bullets.append(projectile(round(player.x + player.width//2), round(player.y + player.height//2), 6, (0,0,0), facing))
        shootLoop = 1

    if keys[pygame.K_LEFT] and player.x > 0:
        player.x -= player.vel
        player.left = True
        player.right = False
        player.standing = False
    elif keys[pygame.K_RIGHT] and player.x < (screenWidth - player.width):
        player.x += player.vel
        player.right = True
        player.left = False
        player.standing = False
    else:
        player.walkCount = 0
        player.standing = True

    if not (player.isJump):
        if keys[pygame.K_UP]:
            player.isJump = True
            #player.right = False
            #player.left = False
            player.walkCount = 0
    else:
        if player.jumpCount >= -10:
            neg = 1
            if player.jumpCount < 0:
                neg = -1
            player.y -= (player.jumpCount ** 2) / 1.5 * neg
            player.jumpCount -= 1
        else:
            player.isJump = False
            player.jumpCount = 10

    #if goblin.rect == player.rect:
    if player.hitbox[1] < goblin.hitbox[1] + goblin.hitbox[3] and player.hitbox[1] + player.hitbox[3] > goblin.hitbox[1] and goblin.visible:
        if player.hitbox[0] + player.hitbox[2] > goblin.hitbox[0] and player.hitbox[0] < goblin.hitbox[0] + goblin.hitbox[2]:
            player.playerHit()
            score -= 5

    redrawGameWindow()
pygame.quit()

"""def main():
if __name__ == '__main__':"""