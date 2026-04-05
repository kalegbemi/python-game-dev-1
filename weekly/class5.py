import pygame
import sys

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mini Code Battle")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 32)

WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

player = pygame.Rect(100, 100, 80, 80)

enemy1 = pygame.Rect(400, 300, 50, 50)
enemy2 = pygame.Rect(500, 200, 50, 50)
enemy3 = pygame.Rect(400, 200, 50, 50)
enemy4 = pygame.Rect(200, 300, 50, 50)
enemy5 = pygame.Rect(500, 300, 50, 50)

enemies = [enemy1, enemy2, enemy3, enemy4, enemy5]

# Game State / statistics---
score = 0
lives = 3

# UI Update Functions---
def updateScore(s):
    score_text = font.render(f"Score: {s}", True, BLACK)
    screen.blit(score_text, (10, 10))

def updateLives(l):
    lives_text = font.render(f"Lives: {l}", True, BLACK)
    screen.blit(lives_text, (10, 45))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x -= 5
    if keys[pygame.K_RIGHT]:
        player.x += 5
    if keys[pygame.K_UP]:
        player.y -= 5
    if keys[pygame.K_DOWN]:
        player.y += 5

    if player.x < 0:
        player.x = 0
    if player.x > 720:
        player.x = 720
    if player.y < 0:
        player.y = 0
    if player.y > 520:
        player.y = 520

    for enemy in enemies[:]:
        if player.colliderect(enemy):
            print("Enemy Hit!")
            enemies.remove(enemy)
            score += 1

    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, player)

    for enemy in enemies:
        pygame.draw.rect(screen, RED, enemy)

    # Update UI---
    updateScore(score)
    updateLives(lives)

    pygame.display.flip()
    clock.tick(60)