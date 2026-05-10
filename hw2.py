import pygame

pygame.init()

screen = pygame.display.set_mode((600, 600))

# picture
balloon = pygame.image.load("balloon.png")

y = 600

running = True
while running:

    screen.fill((135, 206, 235))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # draw balloon picture
    screen.blit(balloon, (250, y))

    # move balloon up
    y -= 2

    pygame.display.update()

pygame.quit()