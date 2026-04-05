import pygame
import sys
import os

pygame.init()
pygame.mixer.init()

# --- Setup Screen ---
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mini Code Battle")
font = pygame.font.SysFont("Arial", 32)
clock = pygame.time.Clock()

# --- Colors ---
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
GOLD = (255, 215, 0)

# --- Image Loader ---
def load_image(name, color_fallback, width, height):
    try:
        base_path = os.path.dirname(__file__)
        image_path = os.path.join(base_path, "sprite", name)
        img = pygame.image.load(image_path).convert_alpha()
        img = pygame.transform.scale(img, (width, height))
        return img
    except Exception:
        surface = pygame.Surface((width, height), pygame.SRCALPHA)
        surface.fill(color_fallback)
        return surface

# --- Load Images ---
player_img = load_image("playerA-removebg.png", BLUE, 80, 80)
enemy_img = load_image("munchkin.png", RED, 50, 50)
background_img = load_image("background1.png", WHITE, 800, 600)

# --- Optional Sounds ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
hit_sound_path = os.path.join(BASE_DIR, "hammer-woosh.wav")
win_sound_path = os.path.join(BASE_DIR, "winner-awards.wav")

hit_sound = None
win_sound = None

try:
    hit_sound = pygame.mixer.Sound(hit_sound_path)
    hit_sound.set_volume(0.3)
except Exception:
    hit_sound = None

try:
    win_sound = pygame.mixer.Sound(win_sound_path)
    win_sound.set_volume(0.3)
except Exception:
    win_sound = None

# --- Game Objects ---
player = pygame.Rect(100, 100, 80, 80)

enemy1 = pygame.Rect(400, 300, 50, 50)
enemy2 = pygame.Rect(500, 200, 50, 50)
enemy3 = pygame.Rect(400, 200, 50, 50)
enemy4 = pygame.Rect(200, 300, 50, 50)
enemy5 = pygame.Rect(500, 300, 50, 50)

enemies = [enemy1, enemy2, enemy3, enemy4, enemy5]

# --- Game State ---
score = 0
lives = 3
game_won = False

# --- Functions ---
def updateScore(s):
    score_text = font.render(f"Score: {s}", True, BLACK)
    screen.blit(score_text, (10, 10))

def updateLives(l):
    lives_text = font.render(f"Lives: {l}", True, BLACK)
    screen.blit(lives_text, (10, 45))

# --- Main Game Loop ---
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if game_won and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                pygame.quit()
                sys.exit()

    if not game_won:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.x -= 5
        if keys[pygame.K_RIGHT]:
            player.x += 5
        if keys[pygame.K_UP]:
            player.y -= 5
        if keys[pygame.K_DOWN]:
            player.y += 5

        # Keep player on screen
        if player.x < 0:
            player.x = 0
        if player.x > 720:
            player.x = 720
        if player.y < 0:
            player.y = 0
        if player.y > 520:
            player.y = 520

        # Collision detection
        for enemy in enemies[:]:
            if player.colliderect(enemy):
                enemies.remove(enemy)
                score += 1
                if hit_sound:
                    hit_sound.play()

        # Win condition
        if len(enemies) == 0:
            game_won = True
            if win_sound:
                win_sound.play()

    # --- Drawing ---
    screen.blit(background_img, (0, 0))
    screen.blit(player_img, player)

    for enemy in enemies:
        screen.blit(enemy_img, enemy)

    updateScore(score)
    updateLives(lives)

    if game_won:
        win_text = font.render("You Win! Press Space to Exit", True, GOLD)
        text_rect = win_text.get_rect(center=(400, 300))
        screen.blit(win_text, text_rect)

    pygame.display.flip()
    clock.tick(60)