import pygame
import time

pygame.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Birthday Message")

font = pygame.font.SysFont(None, 80)

screen.fill("pink")
pygame.display.update()

time.sleep(3)

text = font.render("Happy Birthday!", True, "red")
text_rect = text.get_rect(center=(WIDTH//2, HEIGHT//2))

screen.blit(text, text_rect)
pygame.display.update()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()