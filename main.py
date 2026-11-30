from pygame import image, display, mixer, sprite
from pygame.locals import *
from random import *
from enemy import Small, Medium, Large
import traceback, pygame, bullet, supply, player

pygame.init()
mixer.init()
bg_size    = width, height = 480, 700
screen     = display.set_mode(bg_size)
background = image.load('images/background.png').convert()
BLACK      = (0, 0, 0)
WHITE      = (255, 255, 255)
RED        = (255, 0, 0)
GREEN      = (0, 255, 0)

#Load SFX
mixer.music.load('sound/game_music.ogg')
mixer.music.set_volume(0.5)
bullet_sound = pygame.mixer.Sound("sound/bullet.wav")
bullet_sound.set_volume(0.5)
bomb_sound = pygame.mixer.Sound("sound/use_bomb.wav")
bomb_sound.set_volume(0.5)
supply_sound = pygame.mixer.Sound("sound/supply.wav")
supply_sound.set_volume(0.5)
bomb_supply_sound = pygame.mixer.Sound("sound/get_bomb.wav")
bomb_supply_sound.set_volume(0.5)
bullet_supply_sound = pygame.mixer.Sound("sound/get_bullet.wav")
bullet_supply_sound.set_volume(0.5)
upgrade_sound = pygame.mixer.Sound("sound/upgrade.wav")
upgrade_sound.set_volume(0.5)
enemy3_fly_sound = pygame.mixer.Sound("sound/enemy3_flying.wav")
enemy3_fly_sound.set_volume(0.5)

def add_enemies(grp1, grp2, kind, num):
    for _ in range(num):
        e = kind(bg_size)
        grp1.add(e)
        grp2.add(e)

def speed_on(target, val):
    for each in target:
        each.speed += val

def main():
    mixer.music.play(-1)

    #spawn player
    me = player.Player(bg_size)

    #spawn enemies
    enemies = sprite.Group()
    small   = sprite.Group()
    medium  = sprite.Group()
    large   = sprite.Group()
    add_enemies(small, enemies, Small, 15)
    add_enemies(medium, enemies, Medium, 4)
    add_enemies(large, enemies, Large, 2)

    #spawn bullets
    bullet1_index = bullet2_index = 0
    BULLET_NUM = 4

    bullet1 = [bullet.Bullet1(me.rect.midtop) for _ in range(BULLET_NUM)]
    bullet2 = [bullet.Bullet2((me.rect.centerx + dx, me.rect.centery))
               for _ in range(BULLET_NUM) for dx in (-30, 30)]
    clock = pygame.time.Clock()

    '''#hit pic index
    e1_destroy_index, e2_destroy_index, e3_destroy_index = 0
    me_destroy_index = 0'''

    #tally scores
    score = 0
    score_font = pygame.font.Font('font/font.ttf', 36)

    #pause check
    pause = False
    pause_nor_image      = image.load('images/pause_nor.png').convert_alpha()
    pause_pressed_image  = image.load('images/pause_pressed.png').convert_alpha()
    resume_nor_image     = image.load('images/resume_nor.png').convert_alpha()
    resume_pressed_image = image.load('images/resume_pressed.png').convert_alpha()
    pause_rect = pause_nor_image.get_rect()
    pause_rect.left = width - pause_rect.width - 10
    pause_rect.top  = 10
    pause_image = pause_nor_image

    #difficulty
    level = 1

    #bomb
    bomb_image = image.load('images/bomb.png').convert_alpha()
    bomb_rect  = bomb_image.get_rect()
    bomb_font  = pygame.font.Font('font/font.ttf', 48)
    bomb_num   = 3

    #supply timer
    bullet_supply = supply.Bullet_Sup(bg_size)
    bomb_supply   = supply.Bomb_Sup(bg_size)
    SUPPLY_TIME   = USEREVENT
    pygame.time.set_timer(SUPPLY_TIME, 30*1000)

    #bullet2 timer
    BULLET2_TIME = USEREVENT + 1
    #bullet2 checker
    bullet2_activated = False

    #invincibility timer
    INVINCIBLE_TIME = USEREVENT + 2

    #hp
    hp_image = image.load('images/life.png').convert_alpha()
    hp_rect  = hp_image.get_rect()
    hp_val   = 3

    #prevent reopenning record
    recorded = False

    #game over
    gameover_font  = pygame.font.Font('font/font.ttf', 48)
    restart_image  = image.load('images/restart.png').convert_alpha()
    restart_rect   = restart_image.get_rect()
    gameover_image = image.load('images/quit_game.png').convert_alpha()
    gameover_rect  = gameover_image.get_rect()

    switch_image = True     #switch image
    delay = 100             #

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == QUIT:
                return False

            elif event.type == MOUSEBUTTONDOWN and event.button == 1:
                if hp_val > 0:
                    if pause_rect.collidepoint(event.pos):
                        pause = not pause
                        if pause:
                            pygame.time.set_timer(SUPPLY_TIME, 0)
                            mixer.music.pause()
                            mixer.pause()
                        else:
                            pygame.time.set_timer(SUPPLY_TIME, 30*1000)
                            mixer.music.unpause()
                            mixer.unpause()
                else:
                    if restart_rect.collidepoint(event.pos):
                        return True
                    elif gameover_rect.collidepoint(event.pos):
                        return False

            elif event.type == MOUSEMOTION:
                if pause_rect.collidepoint(event.pos):
                    if pause:
                        pause_image = resume_pressed_image
                    else:
                        pause_image = pause_pressed_image
                else:
                    if pause:
                        pause_image = resume_nor_image
                    else:
                        pause_image = pause_nor_image

            elif event.type == KEYDOWN:
                if event.key == K_SPACE:
                    if bomb_num:
                        bomb_num -= 1
                        bomb_sound.play()
                        for each in enemies:
                            if each.rect.bottom > 0:
                                each.active = False

            elif event.type == SUPPLY_TIME:
                supply_sound.play()
                if choice([True, False]):
                    bomb_supply.reset()
                else:
                    bullet_supply.reset()

            elif event.type == BULLET2_TIME:
                bullet2_activated = False
                pygame.time.set_timer(BULLET2_TIME, 0)

            elif event.type == INVINCIBLE_TIME:
                me.invincible = False
                pygame.time.set_timer(INVINCIBLE_TIME, 0)

        #increase difficulty
        level_up = {2: (50000,   3, 2, 1, 1, 0),
                    3: (300000,  5, 3, 2, 1, 1),
                    4: (600000,  5, 3, 2, 1, 1),
                    5: (1000000, 5, 3, 2, 1, 1),}
        next_level = level + 1
        if next_level in level_up:
            #unfold dict
            threshold, n_small, n_medium, n_large, v_small, v_medium = level_up[next_level]
            if score > threshold:
                level = next_level
                add_enemies(small,  enemies, Small,  n_small)
                add_enemies(medium, enemies, Medium, n_medium)
                add_enemies(large,  enemies, Large,  n_large)
                speed_on(small,  v_small)
                speed_on(medium, v_medium)

        #background
        screen.blit(background, (0, 0))

        #game events
        if hp_val and not pause:
            #movement
            key_pressed = pygame.key.get_pressed()
            if key_pressed[K_w] or key_pressed[K_UP]:
                me.move_up()
            if key_pressed[K_s] or key_pressed[K_DOWN]:
                me.move_down()
            if key_pressed[K_a] or key_pressed[K_LEFT]:
                me.move_left()
            if key_pressed[K_d] or key_pressed[K_RIGHT]:
                me.move_right()

            #supply check
            for sup in [bullet_supply, bomb_supply]:
                if sup.active:
                    sup.move()
                    screen.blit(sup.image, sup.rect)
                    if sprite.collide_mask(sup, me):
                        if sup is bullet_supply:
                            bullet_supply_sound.play()
                            bullet2_activated = True
                            pygame.time.set_timer(BULLET2_TIME, 18*1000)
                        else:
                            bomb_supply_sound.play()
                            if bomb_num < 3:
                                bomb_num += 1
                        sup.active = False

            #shoot
            if not(delay % 10):
                bullet_sound.play()
                if bullet2_activated:
                    bullets = bullet2
                    bullets[bullet2_index].reset((me.rect.centerx - 30, me.rect.centery))
                    bullets[bullet2_index + 1].reset((me.rect.centerx + 30, me.rect.centery))
                    bullet2_index = (bullet2_index + 2) % (BULLET_NUM * 2)      #bullets index offset(0~8)
                else:
                    bullets = bullet1
                    bullets[bullet1_index].reset(me.rect.midtop)                #activate bullet
                    bullet1_index = (bullet1_index + 1) % BULLET_NUM            #bullets index offset(0~4)

            #draw bullets & enemy hit check
            for b in bullets:
                if b.active:
                    b.move()
                    screen.blit(b.image, b.rect)
                    enemy_hit = sprite.spritecollide(b, enemies, False, sprite.collide_mask)
                    if enemy_hit:
                        b.active = False
                        for e in enemy_hit:
                            if e in medium or e in large:
                                e.hit = True
                                e.hp -= 1
                                if e.hp == 0:
                                    e.active = False
                            else:
                                e.active = False

            #draw enemy
            for group in [small, medium, large]:
                for e in group:
                    if e.active:
                        e.move()
                        if e.hit:
                            screen.blit(e.image_hit, e.rect)
                            e.hit = False                        
                        elif isinstance(e, Large):
                            screen.blit(e.images[switch_image], e.rect)
                        else:
                            screen.blit(e.image, e.rect)
                        #hp_bar
                        if isinstance(e, Large) or isinstance(e, Medium):
                            #hp_bar color
                            hp_remain = e.hp / e.max_hp
                            if hp_remain > 0.2:
                                color = GREEN
                            else:
                                color = RED
                            pygame.draw.line(screen, color, (e.rect.left, e.rect.top-5),
                                                (e.rect.left + e.rect.width * hp_remain, e.rect.top-5), 2)
                        #SFX of large
                        if e.rect.bottom > -50 and isinstance(e, Large):
                            enemy3_fly_sound.play()
                    #crash
                    elif (delay % 3) == 0:
                        if e.destroy_index == 0:
                            e.down_sound.play()
                        screen.blit(e.destroy_images[e.destroy_index], e.rect)
                        e.destroy_index += 1
                        if e.destroy_index == len(e.destroy_images):
                            score += e.score
                            e.reset()

            #self collision check
            crash = sprite.spritecollide(me, enemies, False, sprite.collide_mask)
            if crash and not me.invincible:
                me.active = False
                for e in crash:
                    e.active = False

            #draw player
            if me.active:
                if switch_image:
                    screen.blit(me.image1, me.rect)
                else:
                    screen.blit(me.image2, me.rect)
            #crash
            elif (delay % 3) == 0:
                if me.destroy_index == 0:
                    me.down_sound.play()
                screen.blit(me.destroy_images[me.destroy_index], me.rect)
                me.destroy_index += 1
                if me.destroy_index == len(me.destroy_images):
                    hp_val -= 1
                    me.reset()
                    pygame.time.set_timer(INVINCIBLE_TIME, 3*1000)

            #draw bomb num
            bomb_text = bomb_font.render(f'x {bomb_num}', True, WHITE)
            text_rect = bomb_text.get_rect()
            screen.blit(bomb_image, (10, height - bomb_rect.height - 10))
            screen.blit(bomb_text, (bomb_rect.width + 20, height - text_rect.height - 5))

            #draw hp_val
            if hp_val:
                for i in range(hp_val):
                    screen.blit(hp_image, (width-10-(i+1)*hp_rect.width, height-10-hp_rect.height))

            #draw scores
            score_text = score_font.render(f'Score: {str(score)}', True, WHITE)
            screen.blit(score_text, (10, 5))

        #game over
        elif hp_val == 0:
            #turn off sounds
            mixer.music.stop()
            mixer.stop()

            #stop sup
            pygame.time.set_timer(SUPPLY_TIME, 0)

            #write record
            if not recorded:
                recorded = True
                try:
                    with open('record.txt', 'r') as f:
                        record_score = int(f.read())
                except (FileNotFoundError, ValueError):
                    record_score = 0
                if score > record_score:
                    with open('record.txt', 'w') as f:
                        f.write(str(score))

            #draw ending
            record_score_text = score_font.render(f'Best Record: {record_score}', True, BLACK)
            screen.blit(record_score_text, (50, 50))
            gameover_text = gameover_font.render(f'Your Scores: {score}', True, BLACK)
            gameover_text_rect = gameover_text.get_rect()
            gameover_text_rect.left = (width - gameover_text_rect.width) // 2
            gameover_text_rect.top  = height // 3
            screen.blit(gameover_text, gameover_text_rect)

            #draw restart & quit
            for n, (rect, img) in enumerate([(restart_rect, restart_image),
                                 (gameover_rect, gameover_image)]):
                rect.centerx = width // 2
                rect.top = gameover_text_rect.bottom + 50 + n * 50
                screen.blit(img, rect)

        #draw pause
        screen.blit(pause_image, pause_rect)

        #switch images
        if (delay % 10) == 0:
            switch_image = not switch_image

        #loop
        delay -= 1
        if not delay:
            delay = 100

        display.flip()
        clock.tick(60)

if __name__ == "__main__":
    try:
        while main():
            pass
    except Exception:
        traceback.print_exc()
        input()
    finally:
        pygame.quit()