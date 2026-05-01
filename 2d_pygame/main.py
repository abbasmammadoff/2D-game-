import pygame
import os
import random

pygame.init()
pygame.font.init()

WIDTH, HEIGHT = 1000, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Angry Anvils")

RED = (255, 0, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GROUND = pygame.Rect(0, 530, WIDTH, 10)

# BACKGROUND_MUSIC = pygame.mixer.Sound(os.path.join('Assets', 'background.mp3'))
ANVIL_HIT_SOUND = pygame.mixer.Sound(os.path.join('Assets', 'anvil.mp3'))
ANVIL_HIT_SOUND.set_volume(1)
LEVEL100_300_SOUND = pygame.mixer.Sound(os.path.join('Assets', 'level_up_100_300.mp3'))
LEVEL100_300_SOUND.set_volume(0.5)
LEVEL500_SOUND = pygame.mixer.Sound(os.path.join('Assets', 'level_up_500.mp3'))
LEVEL500_SOUND.set_volume(0.5)
pygame.mixer.music.load(os.path.join('Assets', 'background_music.mp3'))
pygame.mixer.music.set_volume(0.1)
pygame.mixer.music.play(-1)
WIN_SOUND = pygame.mixer.Sound(os.path.join('Assets', 'winner.mp3'))
WIN_SOUND.set_volume(0.2)
LOST1_SOUND = pygame.mixer.Sound(os.path.join('Assets', 'lost1.mp3'))
LOST1_SOUND.set_volume(0.3)



FPS = 60
VEL = 5  
CHAR_WIDTH, CHAR_HEIGHT = 55, 70
JUMP_VELOCITY = 20
GRAVITY = 1
ANVIL_VEL = 7
HEART_SPAWNED_100 = False
HEART_SPAWNED_200 = False
HEART_SPAWNED_500 = False
hearts = []
CHAR1_MAX = 3
CHAR2_MAX = 4
played_100 = False
played_300 = False
played_500 = False

CHAR1_HIT = pygame.USEREVENT + 1
CHAR2_HIT = pygame.USEREVENT + 2

BACKGROUND = pygame.image.load(os.path.join('Assets', 'background2.png'))
BACKGROUND = pygame.transform.scale(BACKGROUND, (WIDTH, HEIGHT))

# ANVIL and HEARTH
ANVIL_IMAGE = pygame.image.load(os.path.join('Assets', 'anvil.png'))
ANVIL = pygame.transform.scale(ANVIL_IMAGE, (50, 50))
HEART_IMG = pygame.image.load(os.path.join('Assets', 'heart.png'))
HEART = pygame.transform.scale(HEART_IMG, (30, 30))

# ABOUT FIRST CHARACTER
FIRST_CHAR_IMAGE = pygame.image.load(
    os.path.join('Assets', 'jetpackSTICKMAN.png'))
FIRST_CHAR = pygame.transform.scale(
    FIRST_CHAR_IMAGE, (CHAR_WIDTH, CHAR_HEIGHT))

FIRST_CHAR_ROTATE = pygame.transform.rotate(pygame.transform.scale(
    FIRST_CHAR_IMAGE, (CHAR_WIDTH, CHAR_HEIGHT)), 90)

# ABOUT SECOND CHARACTER
SECOND_CHAR_IMAGE = pygame.image.load(
    os.path.join('Assets', 'penguin.png'))
SECOND_CHAR = pygame.transform.scale(
    SECOND_CHAR_IMAGE, (CHAR_WIDTH, CHAR_HEIGHT))

SECOND_CHAR_ROTATE = pygame.transform.rotate(pygame.transform.scale(
    SECOND_CHAR_IMAGE, (CHAR_WIDTH, CHAR_HEIGHT)), 90)


# ABOUT THIRD CHARACTER - (PLANING TO ADD NEW THINGS)
# THIRD_CHAR_IMAGE = pygame.image.load(
#     os.path.join('Assets', 'superman.png'))
# THIRD_CHAR = pygame.transform.scale(
#     THIRD_CHAR_IMAGE, (CHAR_WIDTH, CHAR_HEIGHT))
#
# THIRD_CHAR_ROTATE = pygame.transform.rotate(pygame.transform.scale(
#     THIRD_CHAR_IMAGE, (CHAR_WIDTH, CHAR_HEIGHT)), 90)


def char1_handle_movement(keys_pressed, first_c, second_c):
    # LEFT
    if keys_pressed[pygame.K_a] and first_c.x - VEL > -15:
        next_rect = first_c.move(-VEL, 0)
        if not is_colliding(next_rect, second_c):
            first_c.x -= VEL

    # RIGHT
    if keys_pressed[pygame.K_d] and first_c.x + first_c.width + VEL < WIDTH + 3:
        next_rect = first_c.move(VEL, 0)
        if not is_colliding(next_rect, second_c):
            first_c.x += VEL

    # UP
    if keys_pressed[pygame.K_w] and first_c.y - VEL > 0:
        next_rect = first_c.move(0, -VEL)
        if not is_colliding(next_rect, second_c):
            first_c.y -= VEL

    # DOWN
    if keys_pressed[pygame.K_s] and first_c.bottom + VEL < GROUND.y:
        next_rect = first_c.move(0, VEL)
        if not is_colliding(next_rect, second_c):
            first_c.y += VEL


def char2_handle_movement(keys_pressed, second_c, first_c, second_vel):
    # LEFT
    if (keys_pressed[pygame.K_LEFT] or keys_pressed[pygame.K_j]) and second_c.x - VEL > -3:
        next_rect = second_c.move(-VEL, 0)
        if not is_colliding(next_rect, first_c):
            second_c.x -= VEL

    # RIGHT (
    if (keys_pressed[pygame.K_RIGHT] or keys_pressed[pygame.K_l]) and second_c.x + second_c.width + VEL < WIDTH + 5:
        next_rect = second_c.move(VEL, 0)
        if not is_colliding(next_rect, first_c):
            second_c.x += VEL

    # JUMP
    if (keys_pressed[pygame.K_UP] or keys_pressed[pygame.K_i]) and second_c.bottom >= GROUND.y:
        second_vel = -JUMP_VELOCITY

    second_vel += GRAVITY
    next_rect = second_c.move(0, second_vel)

    if not is_colliding(next_rect, first_c):
        second_c.y += second_vel

    if second_c.bottom >= GROUND.y:
        second_c.bottom = GROUND.y
        second_vel = 0

    return second_vel

# COLLISION DETECTOR
def is_colliding(rect1, rect2):
    return rect1.colliderect(rect2)

# CHARS CANT STUCK IN EACH OTHER
def separate(rect1, rect2):
    if rect1.colliderect(rect2):
        dx_left = rect2.right - rect1.left
        dx_right = rect1.right - rect2.left
        dy_top = rect2.bottom - rect1.top
        dy_bottom = rect1.bottom - rect2.top

        min_overlap = min(dx_left, dx_right, dy_top, dy_bottom)

        if min_overlap == dx_left:
            rect1.left = rect2.right
        elif min_overlap == dx_right:
            rect1.right = rect2.left
        elif min_overlap == dy_top:
            rect1.top = rect2.bottom
        else:
            rect1.bottom = rect2.top


def restart_game():
    def main_loop():
        while True:
            main()

# ANVIL SPAWNER
def spawn_anvils(amount):
    anvils = []
    for i in range(amount):
        x = random.randint(0, WIDTH - 60)
        anvils.append(pygame.Rect(x, -60, 60, 60))
    return anvils

def heart_spawner(amount):
    heart_list = []
    for i in range(amount):
        x = random.randint(0, WIDTH - 40)
        y = random.randint(250, GROUND.y - 40)
        heart_list.append(pygame.Rect(x, y, 30, 30))
    return heart_list


def hearth_spawner_queue(amount):
    heart_list = []
    base_y = random.randint(250, GROUND.y - 40)
    x = random.randint(50, 200)

    for i in range(amount):
        heart_list.append(pygame.Rect(x, base_y, 30, 30))
        x += random.randint(50, 120)

    return heart_list


def win_screen():
    pygame.mixer.music.stop()
    WIN_SOUND.play()
    while True:
        WIN.blit(BACKGROUND, (0, 0))
        font = pygame.font.SysFont("roboto", 48, True)
        text = font.render("SCORE: 1000 CONGRATS! YOU WON!", True, RED)
        msg = font.render("Left Click or SPACE to Restart | Press Q to quit", True, BLACK)

        WIN.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2 - 80))
        WIN.blit(msg, (WIDTH//2 - msg.get_width()//2, HEIGHT//2))
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    pygame.mixer.music.play(-1)
                    main()
                    return
                if event.key == pygame.K_q:
                    pygame.quit()
                    exit()
            if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                pygame.mixer.music.play(-1)
                main()
                return


def game_over_screen():
    while True:
        WIN.blit(BACKGROUND, (0, 0))
        font = pygame.font.SysFont("roboto", 48, True)
        text = font.render("YOU LOST!", True, RED)
        msg = font.render("Left Click or SPACE to Restart | Press Q to quit", True, BLACK)

        WIN.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2 - 80))
        WIN.blit(msg, (WIDTH//2 - msg.get_width()//2, HEIGHT//2))
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    pygame.mixer.music.play(-1)
                    main()
                    return
                if event.key == pygame.K_q:
                    pygame.quit()
                    exit()
            if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                pygame.mixer.music.play(-1)
                main()
                return


def draw_health(char1_health, char2_health):
    # CHAR 1 HEALTH
    for i in range(char1_health):
        WIN.blit(HEART, (10 + i * 35, 10))
    #CHAR 2 HEALTH
    for i in range(char2_health):
        WIN.blit(HEART, (WIDTH - (i+1) * 35 - 10, 10))

    font = pygame.font.SysFont("roboto", 28, True)
    p1 = font.render("Player 1 Max Health", True, RED)
    p2 = font.render("Player 2 Max Health", True, RED)

    WIN.blit(p1, (10, 45))
    WIN.blit(p2, (WIDTH - p2.get_width() - 10, 45))

# SHOWS ON SCREEN - BASICALLY DRAWS
def draw_window(first_c, second_c, anvils, char1_health, char2_health):
    WIN.blit(BACKGROUND, (0, 0))
    pygame.draw.rect(WIN, BLACK, GROUND)
    WIN.blit(FIRST_CHAR, (first_c.x, first_c.y))
    WIN.blit(SECOND_CHAR, (second_c.x, second_c.y))

    for anvil in anvils:
        WIN.blit(ANVIL, (anvil.x, anvil.y))

    for heart in hearts:
        WIN.blit(HEART, (heart.x, heart.y))

    draw_health(char1_health, char2_health)

    pygame.display.update()


# MAIN THINGS
def main():
    global HEART_SPAWNED_100, HEART_SPAWNED_200, HEART_SPAWNED_500
    global played_100, played_300, played_500
    first_c = pygame.Rect(250, 440, CHAR_WIDTH, CHAR_HEIGHT)
    second_c = pygame.Rect(750, 470, CHAR_WIDTH, CHAR_HEIGHT)

    second_vel = 0

    clock = pygame.time.Clock()
    run = True
    char1_dead = False
    char2_dead = False

    score = 0
    anvil_speed = 7
    anvil_amount = 3
    anvils = spawn_anvils(anvil_amount)
    char1_health = 3
    char2_health = 4


    while run:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        keys_pressed = pygame.key.get_pressed()


        char1_handle_movement(keys_pressed, first_c, second_c)
        second_vel = char2_handle_movement(keys_pressed, second_c, first_c, second_vel)
        separate(first_c, second_c)
        separate(second_c, first_c)

        if char1_dead or char2_dead:
            pygame.mixer.music.stop()
            LOST1_SOUND.play()
            game_over_screen()
            main()  #restarts
            return

        for anvil in anvils[:]:
            anvil.y += anvil_speed

            # HIT CHARS
            if anvil.colliderect(first_c) and not char1_dead:
                char1_health -= 1
                print("CHAR 1 HIT! Health:", char1_health)
                anvils.remove(anvil)
                ANVIL_HIT_SOUND.play()

                if char1_health <= 0:
                    char1_dead = True  # dead
                    LOST1_SOUND.play()
                    pygame.mixer.music.stop()


            if anvil.colliderect(second_c) and not char2_dead:
                char2_health -= 1
                print("CHAR 2 HIT! Health:", char2_health)
                anvils.remove(anvil)
                ANVIL_HIT_SOUND.play()

                if char2_health <= 0:
                    char2_dead = True  # dead
                    LOST1_SOUND.play()
                    pygame.mixer.music.stop()

            if char1_dead == True or char2_dead == True:
                print("You Lost Try Again")
                pass

            # IF TOUCHES GROUND
            if anvil.bottom >= GROUND.y:
                score += 1
                anvils.remove(anvil)

        # difficulty
        if len(anvils) == 0:
            if score >= 500:
                anvil_amount = random.randint(6, 8)
                anvil_speed = 10
            elif score >= 300:
                anvil_amount = 5
                anvil_speed = 9
            elif score >= 100:
                anvil_amount = random.randint(3, 4)
                anvil_speed = 8
            else:
                anvil_amount = random.randint(2, 3)
                anvil_speed = 7

            anvils = spawn_anvils(anvil_amount)

        for heart in hearts[:]:
            if first_c.colliderect(heart):
                if char1_health < CHAR1_MAX:
                    char1_health += 1
                hearts.remove(heart)

            if second_c.colliderect(heart):
                if char2_health < CHAR2_MAX:
                    char2_health += 1
                hearts.remove(heart)


        if score >= 100 and not HEART_SPAWNED_100:
            HEART_SPAWNED_100 = True
            hearts.extend(heart_spawner(1))

        if score >= 200 and not HEART_SPAWNED_200:
            HEART_SPAWNED_200 = True
            hearts.extend(heart_spawner(2))

        if score >= 500 and not HEART_SPAWNED_500:
            HEART_SPAWNED_500 = True
            hearts.extend(hearth_spawner_queue(5))

        # music
        if score >= 100 and not played_100:
            LEVEL100_300_SOUND.play()
            played_100 = True

        if score >= 300 and not played_300:
            LEVEL100_300_SOUND.play()
            played_300 = True

        if score >= 500 and not played_500:
            LEVEL500_SOUND.play()
            played_500 = True

        if score >= 1000:
            win_screen()
            main()
            return

        draw_window(first_c, second_c, anvils, char1_health, char2_health)


    pygame.quit()



if __name__ == '__main__':
    main()


