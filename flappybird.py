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

run = True
while run:
    clock.tick(fps)

    screen.blit(bg, (0, 0))
    screen.blit(ground, (ground_scroll, ground_y))
    ground_scroll -= scroll_speed
    if abs(ground_scroll) > 40:
        ground_scroll = 0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    pygame.display.update()
pygame.QUIT