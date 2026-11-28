from pygame import sprite, image, mask

class Bullet(sprite.Sprite):
    img_path = ''
    speed = 12
    def __init__(self, position):
        super().__init__()
        self.image = image.load(self.img_path).convert_alpha()
        self.rect  = self.image.get_rect()
        self.rect.left, self.rect.top = position
        self.active = False
        self.mask = mask.from_surface(self.image)

    def move(self):
        self.rect.top -= self.speed
        if self.rect.top < 0:
            self.active = False

    def reset(self, position):
        self.rect.left, self.rect.top = position
        self.active = True

class Bullet1(Bullet):
    img_path = 'images/bullet1.png'

class Bullet2(Bullet):
    img_path = 'images/bullet2.png'
    speed = 14