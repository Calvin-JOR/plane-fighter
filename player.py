from pygame import sprite, image, mask, mixer

class Player(sprite.Sprite):
    def __init__(self, bg_size):
        super().__init__()
        self.image1 = image.load('images/me1.png').convert_alpha()
        self.image2 = image.load('images/me2.png').convert_alpha()
        self.destroy_images = [image.load(f'images/me_destroy_{i}.png').convert_alpha() 
                               for i in range(1,5)]
        self.down_sound = mixer.Sound("sound/me_down.wav")
        self.down_sound.set_volume(0.5)
        self.rect = self.image1.get_rect()
        self.width, self.height = bg_size
        self.speed = 10
        self.reset()
        self.mask = mask.from_surface(self.image1)
        self.invincible = False

    def move_up(self):
        self.rect.top = max(0, self.rect.top - self.speed)

    def move_down(self):
        self.rect.bottom = min(self.height, self.rect.bottom + self.speed)

    def move_left(self):
        self.rect.left = max(0, self.rect.left - self.speed)

    def move_right(self):
        self.rect.right = min(self.width, self.rect.right + self.speed)

    def reset(self):
        self.rect.centerx = self.width // 2
        self.rect.top  =  self.height - self.rect.height - 60
        self.active = True
        self.invincible = True
        self.destroy_index = 0