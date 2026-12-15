import pygame
from pygame import *

pygame.init()

clock = pygame.time.Clock()

fps = 60

screen_width = 594
screen_height = 394

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Flappy Bird")

ground_hight = 90
ground_y = screen_height - ground_hight

ground_scroll = 0
scroll_speed = 2

from pathlib import Path

Folder = Path(__file__).parent
bg = pygame.image.load(Folder/"flappybirdbg.png")
bg = pygame.transform.scale(bg, (screen_width, ground_y))

ground = pygame.image.load(Folder/ "flappybirdground.png")
ground = pygame.transform.scale(ground, (screen_width + 20, ground_hight))

class Bird(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.images = []
        self.index = 0
        self.counter = 0
        for num in range(1, 4):
            img = pygame.image.load(Folder/f"flappybirdflapping{num}.png")
            new_size = (int(img.get_width() * 0.5), int(img.get_height() * 0.5))
            img = pygame.transform.scale(img, new_size)
            self.images.append(img)
        self.image = self.images[self.index]
        self.rect = self.image.get_rect()
        self.rect.center = [x, y]

    def update(self):

        self.counter += 1
        flap_cooldown = 6

        if self.counter > flap_cooldown:
            self.counter = 0
            self.index += 1
            if self.index >= len(self.images):
                self.index = 0
        self.image = self.images[self.index]

bird_group = pygame.sprite.Group()

flappy = Bird (100, int(screen_height / 2))

bird_group.add(flappy)

run = True
while run:
    clock.tick(fps)

    screen.blit(bg, (0, 0))

    bird_group.draw(screen)
    bird_group.update()

    screen.blit(ground, (ground_scroll, ground_y))
    ground_scroll -= scroll_speed
    if abs(ground_scroll) > 40:
        ground_scroll = 0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    pygame.display.update()
pygame.QUIT