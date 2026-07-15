import pygame
import random
import math
import time
from PIL import Image
WIDHT = 1000
HEIGHT = 800

pygame.init()
window = pygame.display.set_mode((WIDHT, HEIGHT))
pygame.display.set_caption('Война Бурмалда🫡😶')

clock = pygame.time.Clock()
FPS = 60


def get_cropped(path: str):
    try:
        img = Image.open(path)
        img = img.convert("RGBA")
        alpha = img.split()[-1]
        bbox = alpha.getbbox()
        if bbox:
            cropped_img = img.crop(bbox)
            cropped_img.save(path)
    except:
        pass



class GameSprite(pygame.sprite.Sprite):
    cache = {}
    def __init__(self, player_image, player_x, player_y, width, height, player_speed):
        super().__init__()
        player_image = 'data/images/' + player_image
        
        if player_image not in GameSprite.cache:
            get_cropped(player_image)
            GameSprite.cache[player_image] = pygame.transform.scale(pygame.image.load(player_image), (width, height))
        self.image = GameSprite.cache[player_image]

        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image,(self.rect.x, self.rect.y))


bullets = []
start_time = time.time()
class Player(GameSprite):
    def __init__(self, player_image, player_x, player_y, width, height, player_speed):
        super().__init__(player_image, player_x, player_y, width, height, player_speed)
        self.start_time = time.time()
        self.end_time = time.time()

    def movement(self):
        keys_pressed = pygame.key.get_pressed()
        
        if keys_pressed[pygame.K_d]:
            self.rect.x += 5

        if keys_pressed[pygame.K_a]:
            self.rect.x -= 5

        if self.rect.x > WIDHT - 130:
            self.rect.x = WIDHT - 130

        if self.rect.x < -30:
            self.rect.x = -30
        self.end_time = time.time()
        if self.end_time - self.start_time >= 0.2:
            if keys_pressed[pygame.K_SPACE]:
                banana = Bullet('банан.png', self.rect.x, self.rect.y, 20, 30, 5)
                bullets.append(banana)
                self.start_time = time.time()


class Belka(GameSprite):

    def movement(self):

        self.rect.y += self.speed
        





class Area():
    def __init__(self, x, y, width, heigh, color):
        self.rect = pygame.Rect(x, y, width, heigh)
        self.fill_color = color
    def set_color(self, color):
        self.fill_color = color

    def draws(self): 
        window.blit(self.image,(self.rect.x, self.rect.y))

    def set_text(self, text, fsize , text_color):
        self.text = text
        self.image = pygame.font.Font(None, fsize).render(text, True, text_color)


class Bullet(GameSprite):
    def movement(self):
        self.rect.y -= self.speed
        

killed_enemies_text = Area(0, 30, 40, 20, 'black')
skipped_enemies_text = Area(0, 0, 40, 20, 'black')
 
background = GameSprite('огород.png', 0, 0, WIDHT, HEIGHT, 0)
player = Player('колхозник.png', 500, 600, 200, 200, 5 )

skipped_enemies_count = 0
killed_enemies_count = 0


enemies = []
game = True
killed_enemies_text.set_text('счет:' + '' + str(killed_enemies_count), 30, (0,0,0))
skipped_enemies_text.set_text('Пропущено:' + '' + str(skipped_enemies_count), 30, (0,0,0))
while game:
    

    
    


    background.reset()
    player.reset()
    player.movement()

    
    
        
    if len(enemies) < 5:
        fib = Belka('фсб.png', random.randint(130, 870), random.randint(-200, -150), 130, 130, random.uniform(1, 3))
        enemies.append(fib)

    for enemy in enemies:
        enemy.reset()
        enemy.movement()
        for banana in bullets:
            if pygame.sprite.collide_rect(banana, enemy):
                killed_enemies_count += 1
                killed_enemies_text.set_text('счет:' + '' + str(killed_enemies_count), 30, (0,0,0))
                try:
                    enemies.remove(enemy)
                    bullets.remove(banana)
                except:
                    pass

        if enemy.rect.y > HEIGHT:
            enemies.remove(enemy)
            skipped_enemies_count += 1
            skipped_enemies_text.set_text('Пропущено:' + '' + str(skipped_enemies_count), 30, (0,0,0))

    skipped_enemies_text.draws()
    killed_enemies_text.draws()



    for banana in bullets:
        banana.reset()
        banana.movement()
        if banana.rect.y < 0:
            bullets.remove(banana)

    





    clock.tick(FPS)



    for e in pygame.event.get():
        if e.type == pygame.QUIT:
        
            game = False


    pygame.display.update()



