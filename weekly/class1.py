import pygame
import sys

pygame.init()

# --- Setup Screen ---
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mini Code Battle")
clock = pygame.time.Clock()

# --- Colors ---
WHITE = (255, 255, 255)

# --- Main Game Loop ---
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill(WHITE)

    pygame.display.flip()
    clock.tick(60)