#Create your own shooter

from pygame import *
from random import randint
init()
lives = 3
class player(sprite.Sprite) : 
    def __init__(self, name, x, y) : 
        super().__init__()
        self.name = transform.scale(image.load(name), (65, 65))
        self.rect = self.name.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = 5
    def draw(self):
        window.blit(self.name, (self.rect.x, self.rect.y))

class enemy(sprite.Sprite):
    def __init__(self, name, x, y) :
        super().__init__()
        self.name = transform.scale(image.load(name), (65, 65))
        self.rect = self.name.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = 1
    def draw(self):
        window.blit(self.name, (self.rect.x, self.rect.y))
    def update(self):
        global lives
        self.rect.y = self.rect.y + self.speed
        if self.rect.y > 500:
            lives = lives - 1
            self.rect.y = 0
            self.rect.x = randint(100, 600)    
class bullet(sprite.Sprite):
    def __init__(self, name, x, y) :
        super().__init__()
        self.name = transform.scale(image.load(name), (30, 35))
        self.rect = self.name.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = 3
    def draw(self):
        window.blit(self.name, (self.rect.x, self.rect.y))
    def update(self):
        self.rect.y = self.rect.y - self.speed

       

mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()

dmg = 0

window = display.set_mode((700, 500))
display.set_caption('Galxy Shooter')
background = transform.scale(image.load('galaxy.jpg'), (700, 500))
clock = time.Clock()
t = time.get_ticks()

ship = player('rocket.png', 250, 400)
ufo1 = enemy('ufo.png', 100, 50)
ufo2 = enemy('ufo.png', 200, 100)
ufo3 = enemy('ufo.png', 300, 50)
ufo4 = enemy('ufo.png', 400, 10)
ufo5 = enemy('ufo.png', 500, 70)
bullets = sprite.Group()
enemies = sprite.Group()
enemies.add(ufo1)
enemies.add(ufo2)
enemies.add(ufo3)
enemies.add(ufo4)
enemies.add(ufo5)
print(bullets)
game = True
my_font = font.SysFont('Arial', 36)
while game:
    window.blit(background, (0, 0))
    
    
    lives_left = my_font.render(f'Lives:{lives}', True, (255, 255, 255))
    text_surface = my_font.render(f"Score:{dmg}", True, (255, 255, 255))
    #dmg_score = my_font.render(dmg, True, (255, 255, 255))
    window.blit(text_surface, (10, 10))
    #window.blit(dmg_score, (100, 10))
    window.blit(lives_left, (600, 10))
    ship.draw()
    for i in enemies:
        i.draw()
        i.update()
    '''ufo1.draw()
    ufo2.draw()
    ufo3.draw()
    ufo4.draw()
    ufo5.draw()
    ufo1.update()
    ufo2.update()
    ufo3.update()
    ufo4.update()          
    ufo5.update()'''
    key_press = key.get_pressed()
    hitpoint = sprite.groupcollide(enemies, bullets, True, True)
    
    if hitpoint:
        ufo1new = enemy('ufo.png', randint(100, 600), 50)
        enemies.add(ufo1new)
        dmg = dmg + 1
    

    if key_press[K_SPACE] and time.get_ticks() - t > 500:
        shot = bullet('bullet.png', ship.rect.x, ship.rect.y)
        bullets.add(shot)
        t = time.get_ticks()
    for b in bullets:
        b.draw()
        b.update()
    if key_press[K_RIGHT] and ship.rect.x < 600 : 
        ship.rect.x = ship.rect.x + 10

    if key_press[K_LEFT] and ship.rect.x > 0: 
        ship.rect.x = ship.rect.x - 10 
    
    if dmg > 9:
        while game:
            victory = my_font.render(f'You Won!!!', True, (255, 255, 255))    
            window.blit(victory, (250, 250))    
            for e in event.get():
                if e.type == QUIT:
                    game = False
            display.update()
            clock.tick(60)
    if lives < 1 :
        while game:
            loss = my_font.render(f'You lost!', True, (255, 255, 255)) 
            window.blit(loss, (250, 250))   
            for e in event.get():
                if e.type == QUIT:
                    game = False    
            display.update()
            clock.tick(60)
    for e in event.get():
        if e.type == QUIT:
            game = False
    print(time.get_ticks())
    display.update()
    clock.tick(60)











    



