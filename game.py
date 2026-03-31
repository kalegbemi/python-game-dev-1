import pygame
import sys
import os


pygame.init()
pygame.mixer.init()

# --- Setup Screen ---
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mini Code Battle")
myFont = pygame.font.SysFont("Arial", 32)
clock = pygame.time.Clock()

# print("Current working directory:", os.getcwd())

# --- Sound Setup ---
# Note: pygame.mixer.Sound works best with .wav files. 
# If .mp3 doesn't play, try converting to .wav
hit_sound = None
win_sound = None
hit_sound_ready = None
win_sound_ready = None
enemy_index = 0

# --- Colors ---
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
GOLD = (255, 215, 0)

# Function to load images with error handling
def load_image(name, color_fallback, x, y):
    """Loads an image, or returns a colored square if file is missing."""
    try:
        # Look in the 'images' folder
        base_path = os.path.dirname(__file__)
        print(f"Looking for image in: {base_path}")
        image_path = os.path.join(base_path, "sprite", name)
        print(f"Attempting to load image from: {image_path}")
        img = pygame.image.load(image_path).convert_alpha()
        # Scale it to 50x50 to match our old squares
        # img.set_colorkey((255,255,255))
        img = pygame.transform.scale(img, (x, y))
        return img
    except Exception as e:
        # If file not found, make a colored square instead
        print(f"Error loading image '{name}': {e}. Using fallback color.")
        surface = pygame.Surface((50,50), pygame.SRCALPHA)
        surface.fill(color_fallback)
        return surface


player_img = load_image("playerA-removebg.png", BLUE, 50, 50)
enemy_img = load_image("munchkin.png", RED, 50, 50)
enemy_img1 = load_image("munchkin.png", RED, 50, 50)
enemy_img2 = load_image("munchkin.png", RED, 50, 50)
enemy_img3 = load_image("skeleton.png", RED, 50, 50)
enemy_img4 = load_image("skeleton.png", RED, 50, 50)

# list to hold all enemy images (for future use if we want to randomize)
enemy_images = [enemy_img, enemy_img1, enemy_img2, enemy_img3, enemy_img4]

background_img = load_image("background1.png", WHITE, 800, 600)

# Attempt to load sounds with error handling

# Get the directory where this script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Create full paths to sound files
hit_sound_path = os.path.join(BASE_DIR, "hammer-woosh.wav")
win_sound_path = os.path.join(BASE_DIR, "winner-awards.wav")

# Load sounds with full paths
try:
    hit_sound = pygame.mixer.Sound(hit_sound_path) 
    hit_sound.set_volume(0.3)
    hit_sound_ready = True
    
except Exception as e:
    print(f"Hit sound error: {e}")
    hit_sound_ready = False

try:
    win_sound = pygame.mixer.Sound(win_sound_path)
    win_sound.set_volume(0.3)
    win_sound_ready = True

except FileNotFoundError:
    print("Win sound file not found or unsupported format.")
    win_sound_ready = False


# --- Game Objects ---
player = pygame.Rect(100, 100, 80,80)

# Enemy settings
enemy1 = pygame.Rect(400, 300, 50, 50)
enemy2 = pygame.Rect(500, 200, 50, 50)
enemy3 = pygame.Rect(400, 200, 50, 50)
enemy4 = pygame.Rect(200, 300, 50, 50)
enemy5 = pygame.Rect(500, 300, 50, 50)

# List to hold all enemies
enemies = [enemy1, enemy2, enemy3, enemy4, enemy5]

# Game State
score = 0
game_won = False

# --- Functions ---
def updateScore(s):
    # Render the text
    score_text = myFont.render(f"Score: {s}", True, BLACK)
    # Draw it on the screen
    screen.blit(score_text, (10, 10))

# --- Main Game Loop ---
while True:
    # 1. Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        # Optional: Press Space to exit after winning
        if game_won and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                pygame.quit()
                sys.exit()

    # 2. Game Logic (Movement & Collision)
    if not game_won:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]: player.x -= 5
        if keys[pygame.K_RIGHT]: player.x += 5
        if keys[pygame.K_UP]: player.y -= 5
        if keys[pygame.K_DOWN]: player.y += 5 # Fixed: was missing logic or typo in original

        # Collision Detection
        # IMPORTANT: Use enemies[:] to iterate over a COPY of the list
        for enemy in enemies[:]: 
            if player.colliderect(enemy):
                print("Enemy Hit!")
                score += 1
                enemies.remove(enemy)  # Now safe to remove
                if hit_sound_ready:
                    hit_sound.play()
        
        # Check Win Condition
        if len(enemies) == 0:
            game_won = True
            if win_sound_ready:
                win_sound.play()

    # 3. Drawing (Order Matters!)
    if background_img:
        screen.blit(background_img, (0, 0))
    else:
        screen.fill(WHITE)            
    
    #pygame.draw.rect(screen, BLUE, player) # Step B: Draw Player
    
    # Draw player image instead of rectangle
    screen.blit(player_img, player) 
    
    for enemy, image in zip(enemies, enemy_images):
        screen.blit(image, enemy)  # Step C: Draw Enemies with images
    
    updateScore(score)              # Step D: Draw Score (so it's on top)

    if game_won:                    # Step E: Draw Win Message if won
        win_text = myFont.render(f"You Win!\nscore = {score} \nPress Space to Exit", True, GOLD)
        text_rect = win_text.get_rect(center=(400, 300))
        screen.blit(win_text, text_rect)

    # 4. Update Display
    pygame.display.flip()
    clock.tick(60)