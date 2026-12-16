#import and initiate pygame
import pygame
from pygame import *

pygame.init()


#set fps
clock = pygame.time.Clock()

fps = 60


#make screen
screen_width = 594
screen_height = 394

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Flappy Bird")


#define variables
start = False
game_over = False
pipe_gap = 80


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
        self.rect = self.image.get_rect()
        self.rect.center = [x, y]
        self.vel = 0
        self.clicked = False

    def update(self):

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
        self.rect = self.image.get_rect()
        #position 1 = top, -1 = bottom
        if position == 1:
            self.image = pygame.transform.flip(self.image, False, True)
            self.rect.bottomleft = [x, y - int(pipe_gap / 2)]
        if position == -1:
            self.rect.topleft = [x, y + int(pipe_gap / 2)]
        


pipe_group = pygame.sprite.Group()
bird_group = pygame.sprite.Group()

flappy = Bird (100, int(screen_height / 2))

bird_group.add(flappy)

btm_pipe = pipe (300, int(screen_height / 2), -1)
top_pipe = pipe (300, int(screen_height / 2), 1)
pipe_group.add(btm_pipe)
pipe_group.add(top_pipe)


#game loop
run = True
while run:
    clock.tick(fps)

    #backround
    screen.blit(bg, (0, 0))

    #bird
    bird_group.draw(screen)
    bird_group.update()

    #pipe
    pipe_group.draw(screen)
    pipe_group.update()

    #check if bird has hit ground
    if flappy.rect.bottom > ground_y:
        game_over = True
        start = False

    
    #ground
    screen.blit(ground, (ground_scroll, ground_y))

    #scroll ground
    if start == True and game_over == False:
        ground_scroll -= scroll_speed
        if abs(ground_scroll) > 40:
            ground_scroll = 0

    #start game and close game
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN and start == False and game_over == False:
            start = True
    pygame.display.update()
pygame.QUIT