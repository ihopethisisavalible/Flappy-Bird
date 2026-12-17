#import and initiate pygame
import pygame
from pygame import *
import random

pygame.init()


#set fps
clock = pygame.time.Clock()

fps = 60


#make screen
screen_width = 600
screen_height = 450

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Flappy Bird")




#define variables
start = False
game_over = False
pipe_gap = 120
pipe_frequency = 1500 #ms
last_pipe = pygame.time.get_ticks() - pipe_frequency
score = 0
pass_pipe = False
font = pygame.font.SysFont("Bauhaus 93", 50)
white = (255, 255, 255)
black = (0, 0, 0)
game_over_sfx = pygame.mixer.Sound("gameover.mp3")
sfx_played = False
jump_sfx = pygame.mixer.Sound("jump.mp3")
ding_sfx = pygame.mixer.Sound("ding.mp3")
start_music = True


#set up ground
ground_hight = 90
ground_y = screen_height - ground_hight

ground_scroll = 0
scroll_speed = 2


#get images
from pathlib import Path

Folder = Path(__file__).parent
bg = pygame.image.load(Folder/"flappybirdbg.png")
bg = pygame.transform.scale(bg, (screen_width, ground_y))

ground = pygame.image.load(Folder/ "flappybirdground.png")
ground = pygame.transform.scale(ground, (screen_width + 20, ground_hight))

button_img = pygame.image.load(Folder/"flappybirdrestart.png")


def draw_text(text, font, text_col, x, y):
    img = font.render(text, True, text_col)
    screen.blit(img, (x, y))

def reset_game():
    pipe_group.empty()
    flappy.rect.x = 100
    flappy.rect.y = int(screen_height/ 2)
    score = 0
    return score


#set up bird
class Bird(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.images = []
        self.index = 0
        self.counter = 0
        for num in range(1, 4):
            img = pygame.image.load(Folder/f"flappybirdflapping{num}.png")
            new_size = (int(img.get_width() * 0.3), int(img.get_height() * 0.3))
            img = pygame.transform.scale(img, new_size)
            self.images.append(img)
        self.image = self.images[self.index]
        self.rect = self.image.get_rect(center=(x, y)).inflate(-5, -5)
        self.rect.center = [x, y]
        self.vel = 0
        self.clicked = False

    def update(self):

        if start == False:
            self.vel = 0

        if start == True:

            #gravity
            self.vel += 0.2
            if self.vel > 8:
                self.vel = 8
            if self.rect.bottom < ground_y:
                self.rect.y += int(self.vel)

        if game_over == False:
            #jump
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                self.clicked = True
                self.vel = -5
                
            if pygame.mouse.get_pressed()[0] == 0:
                self.clicked = False


            #flap animation
            self.counter += 1
            flap_cooldown = 6

            if self.counter > flap_cooldown:
                self.counter = 0
                self.index += 1
                if self.index >= len(self.images):
                    self.index = 0
            self.image = self.images[self.index]

            
            #rotate bird
            self.image = pygame.transform.rotate(self.images[self.index], self.vel * -4)

#set up pipe
class pipe(pygame.sprite.Sprite):
    def __init__(self, x, y, position):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(Folder/"flappybirdpipe.png")
        self.rect = self.image.get_rect(center=(x, y)).inflate(-4, -14)
        #position 1 = top, -1 = bot        self.rect = self.image.get_rect(center=(x, y)).inflate(-2, -15)
        if position == 1:
            self.image = pygame.transform.flip(self.image, False, True)
            self.rect.bottomleft = [x, y - int(pipe_gap / 2)]
        if position == -1:
            self.rect.topleft = [x, y + int(pipe_gap / 2)]

    def update(self):
        if game_over == False:
            self.rect.x -= scroll_speed
        if self.rect.right < 0:
            self.kill()
        
class Button():
    def __init__(self, x, y, image):
        self.image = image
        new_size = (int(image.get_width() * 0.6), int(image.get_height() * 0.6))
        self.image = pygame.transform.scale(image, new_size)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

    def draw(self):
        action = False
        pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1:
                action = True

        screen.blit(self.image, (self.rect.x, self.rect.y))

        return action


pipe_group = pygame.sprite.Group()
bird_group = pygame.sprite.Group()

flappy = Bird (100, int(screen_height / 2))

bird_group.add(flappy)

button = Button(int(screen_width / 2), int(screen_height / 2 + 15), button_img)


#game loop
run = True
while run:
    clock.tick(fps)

    #backround
    screen.blit(bg, (0, 0))

    if start_music == True:
        pygame.mixer.music.load("background.mp3")
        pygame.mixer.music.play(-1)
        pygame.mixer.music.set_volume(0.3)
        start_music = False

    #bird
    bird_group.draw(screen)
    bird_group.update()

    #pipe
    pipe_group.draw(screen)
    pipe_group.update()

    #check score
    if len(pipe_group) > 0:
        if bird_group.sprites()[0].rect.left > pipe_group.sprites()[0].rect.left\
            and bird_group.sprites()[0].rect.right < pipe_group.sprites()[0].rect.right\
            and pass_pipe == False:
            pass_pipe = True
        if pass_pipe == True:
            if bird_group.sprites()[0].rect.left > pipe_group.sprites()[0].rect.right:
                score += 1
                ding_sfx.play()
                pass_pipe = False

    if start == True or game_over == True:
        draw_text(str(score), font, black, int(screen_width / 2) - 17, 20)


    #check for collision
    if pygame.sprite.groupcollide(bird_group, pipe_group, False, False) or flappy.rect.top < 0:
        game_over = True

    #check if bird has hit ground
    if flappy.rect.bottom >= ground_y:
        game_over = True
        start = False

    
    #ground
    screen.blit(ground, (ground_scroll, ground_y))

    
    if start == True and game_over == False:

       
        #make pipes
        time_now = pygame.time.get_ticks()
        if time_now - last_pipe > pipe_frequency:
            pipe_height = random.randint(-60, 60)
            btm_pipe = pipe (screen_width, int(screen_height / 2) + pipe_height - 40, -1)
            top_pipe = pipe (screen_width, int(screen_height / 2) + pipe_height - 40, 1)
            pipe_group.add(btm_pipe)
            pipe_group.add(top_pipe)
            last_pipe = time_now


        #scroll ground
        ground_scroll -= scroll_speed
        if abs(ground_scroll) > 40:
            ground_scroll = 0


    #start message
    if start == False and game_over == False:
        draw_text("Click anywhere to start!", font, black, 20, 20)

    if game_over == True:
        if sfx_played == False:
            game_over_sfx.play()
            sfx_played = True
    
        if button.draw() == True:
            game_over = False
            sfx_played = False
            score = reset_game()

    #start game and close game
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN and start == False and game_over == False:
            start = True

    
    pygame.display.update()
pygame.QUIT