import pygame
from pygame import *

pygame.init()

screen_width = 594
screen_height = 394

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Flappy Bird")

ground_hight = 90
ground_y = screen_height - ground_hight

from pathlib import Path

Folder = Path(__file__).parent
bg = pygame.image.load(Folder/"flappybirdbg.png")
bg = pygame.transform.scale(bg, (screen_width, ground_y))

ground = pygame.image.load(Folder/ "flappybirdground.png")
ground = pygame.transform.scale(ground, (screen_width, ground_hight))

run = True
while run:

    screen.blit(bg, (0, 0))
    screen.blit(ground, (0, ground_y))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    pygame.display.update()
pygame.QUIT