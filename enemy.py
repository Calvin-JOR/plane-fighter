from pygame import sprite, image, mask, mixer
from random import randint

class Enemy(sprite.Sprite):
    score  = 1000
    max_hp = 1
    speed  = 2
    spawn_range = (-5, 0)
    has_hp_bar = False

    def __init__(self, bg_size):
        super().__init__()
        self.load_images()
        self.destroy_images = [image.load(f'images/enemy{self.num}_down{i}.png').convert_alpha() 
                               for i in range(1,5)]
        self.down_sound = mixer.Sound(f'sound/enemy{self.num}_down.wav')
        self.down_sound.set_volume(0.5)
        self.rect = self.image.get_rect()
        self.width, self.height = bg_size    
        self.mask = mask.from_surface(self.image)
        self.hit = False
        self.reset()

    def load_images(self):
        self.image = image.load(f'images/enemy{self.num}.png').convert_alpha()

    def move(self):
        if self.rect.top < self.height:
            self.rect.top += self.speed
        else:
            self.reset()

    def reset(self):
        self.rect.left = randint(0, self.width - self.rect.width)
        low, high = self.spawn_range
        self.rect.top  = randint(low * self.height, high * self.height)
        self.hp = self.max_hp
        self.active = True
        self.destroy_index = 0

class Small(Enemy):
    num = 1

class HitEnemy(Enemy):
    def __init__(self, bg_size):
        super().__init__(bg_size)
        self.image_hit = image.load(f'images/enemy{self.num}_hit.png').convert_alpha()

class Medium(HitEnemy):
    score  = 2000
    num    = 2
    speed  = 1
    max_hp = 8
    spawn_range = (-10, -1)
    has_hp_bar  = True

class Large(HitEnemy):
    score  = 4000
    num    = 3
    speed  = 1
    max_hp = 20
    spawn_range = (-15, -5)
    has_hp_bar  = True

    def __init__(self, bg_size):
        super().__init__(bg_size)
        self.destroy_images = [image.load(f'images/enemy{self.num}_down{i}.png').convert_alpha() 
                               for i in range(1,7)]

    def load_images(self):
        self.images = [image.load(f'images/enemy{self.num}_n{i}.png').convert_alpha() for i in range(1, 3)]
        self.image = self.image1 = self.images[0]
        self.image2 = self.images[1]