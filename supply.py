from pygame import sprite, image, mask
from random import *

class Supply(sprite.Sprite):
    img_path = ''
    def __init__(self, bg_size):
        super().__init__()
        self.image = image.load(self.img_path).convert_alpha()
        self.rect  = self.image.get_rect()
        self.width, self.height = bg_size[0], bg_size[1]
        self.rect.left, self.rect.bottom = \
            randint(0, self.width - self.rect.width), 100
        self.speed = 5
        self.active = False
        self.mask  = mask.from_surface(self.image)

    def move(self):
        if self.rect.top < self.height:
            self.rect.top += self.speed
        else:
            self.active = False

    def reset(self):
        self.active = True
        self.rect.left, self.rect.bottom = \
            randint(0, self.width - self.rect.width), 100

class Bullet_Sup(Supply):
    img_path = 'images/bullet_supply.png'

class Bomb_Sup(Supply):
    img_path = 'images/bomb_supply.png'