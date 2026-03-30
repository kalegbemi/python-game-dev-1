import pygame
import sys
import os
import random

pygame.init()
pygame.mixer.init()

# =========================================================
# WEEK 1 - SPAWNABLES AND BASIC GAME MECHANIC
# Students learn:
# - what game objects are
# - how to place a player and enemies on the screen
# - how movement works
# =========================================================

# --- Screen setup ---
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Code Battle")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 28)

# --- Colours ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (50, 100, 255)
RED = (220, 60, 60)
GOLD = (255, 215, 0)
GREEN = (40, 180, 90)

# --- Image loading helper ---
# This lets us use pictures if they exist.
# If the image is missing, we fall back to a plain coloured box.
def load_image(name, fallback_color, w, h):
    try:
        base_path = os.path.dirname(__file__)
        image_path = os.path.join(base_path, "sprite", name)
        img = pygame.image.load(image_path).convert_alpha()
        img = pygame.transform.scale(img, (w, h))
        return img
    except:
        surface = pygame.Surface((w, h), pygame.SRCALPHA)
        surface.fill(fallback_color)
        return surface

# --- Load images ---
player_img = load_image("playerA-removebg.png", BLUE, 70, 70)
enemy_img = load_image("munchkin.png", RED, 50, 50)
background_img = load_image("background1.png", WHITE, WIDTH, HEIGHT)

# --- Spawnable objects ---
# A spawnable is any object we can place into the game.
player = pygame.Rect(100, 100, 70, 70)

# Enemies can be placed one by one...
enemy1 = pygame.Rect(400, 300, 50, 50)
enemy2 = pygame.Rect(500, 200, 50, 50)

# ...or stored together inside a list
enemies = [enemy1, enemy2]

# --- Optional class activity for Week 1 ---
# Students can add more enemies here:
# enemies.append(pygame.Rect(200, 150, 50, 50))
# enemies.append(pygame.Rect(600, 350, 50, 50))

# =========================================================
# WEEK 2 - GOALS
# Students learn:
# - what a goal is in a game
# - how to know when the player has won
# - how to create simple win rules
# =========================================================

score = 0
goal_text = "Touch all enemies to win!"
game_won = False

# Another possible goal idea for class:
# goal_text = "Reach score 3 to win!"
# Then students can change the win rule later.

# =========================================================
# WEEK 3 - PROPERTIES
# Students learn:
# - properties are values that change how objects behave
# - examples: player speed, enemy size, number of enemies
# =========================================================

player_speed = 5
enemy_size = 50
player_lives = 3

# Students can experiment with these:
# player_speed = 8   # faster player
# player_speed = 3   # slower player

# Optional challenge:
# make a "super mode"
# player_speed = 10

# =========================================================
# WEEK 4 - GAME STATISTICS
# Students learn:
# - how to show score, lives, and messages on screen
# - how games keep track of progress
# =========================================================

def draw_stats():
    score_text = font.render(f"Score: {score}", True, BLACK)
    lives_text = font.render(f"Lives: {player_lives}", True, BLACK)
    goal_label = font.render(goal_text, True, GREEN)

    screen.blit(score_text, (10, 10))
    screen.blit(lives_text, (10, 45))
    screen.blit(goal_label, (10, 80))

# =========================================================
# WEEK 5 - FULL GAME LOOP / REVIEW OF ALL CONCEPTS
# Students combine:
# - spawnables
# - goals
# - properties
# - game statistics
# =========================================================

while True:
    # -----------------------------
    # 1. EVENTS
    # This checks actions like closing the window
    # -----------------------------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # -----------------------------
    # 2. MOVEMENT / GAME MECHANIC
    # The player moves with arrow keys
    # -----------------------------
    if not game_won:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player.x -= player_speed
        if keys[pygame.K_RIGHT]:
            player.x += player_speed
        if keys[pygame.K_UP]:
            player.y -= player_speed
        if keys[pygame.K_DOWN]:
            player.y += player_speed

        # Keep player inside the screen
        if player.left < 0:
            player.left = 0
        if player.right > WIDTH:
            player.right = WIDTH
        if player.top < 0:
            player.top = 0
        if player.bottom > HEIGHT:
            player.bottom = HEIGHT

        # -----------------------------
        # 3. COLLISION
        # If player touches an enemy, remove it and increase score
        # -----------------------------
        for enemy in enemies[:]:
            if player.colliderect(enemy):
                score += 1
                enemies.remove(enemy)

        # -----------------------------
        # 4. GOAL CHECK
        # Win when all enemies are gone
        # -----------------------------
        if len(enemies) == 0:
            game_won = True

    # -----------------------------
    # 5. DRAW EVERYTHING
    # Background first, then player, then enemies, then text
    # -----------------------------
    screen.blit(background_img, (0, 0))
    screen.blit(player_img, player)

    for enemy in enemies:
        screen.blit(enemy_img, enemy)

    draw_stats()

    if game_won:
        win_text = font.render("You Win! Great job!", True, GOLD)
        screen.blit(win_text, (260, 280))

    # -----------------------------
    # 6. UPDATE SCREEN
    # -----------------------------
    pygame.display.flip()
    clock.tick(60)