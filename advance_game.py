# import and start game
import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mini CodeCombat")
clock = pygame.time.Clock()

# import pygame → We are bringing in game tools.

# pygame.init() → Turn the game engine ON.

# set_mode((800, 600)) → Create a window.

# clock → Controls game speed.

# step 2: create a player class to represent the player character. This will include properties like position, health, and methods for movement and drawing the player on the screen.
class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 40, 40)
        self.color = (0, 0, 255)
        self.health = 100
        self.speed = 5

    def move(self, keys):
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed

    def draw(self):
        pygame.draw.rect(screen, self.color, self.rect)


# create gameObject class for sprites
class GameObject(pygame.sprite.Sprite):
    def __init__(self, image_path, x, y, width=50, height=50):
        super().__init__()
        image = pygame.image.load(image_path)
        self.image = pygame.transform.scale(image, (width, height))
        self.rect = self.image.get_rect()
        self.rect.position = (x, y)


    def move(self, keys):
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed


class Hero(GameObject):
    def __init__(self, image_path, x, y):
        super().__init__(image_path, x, y)
        self.health = 100
        self.speed = 5


class Enemy(GameObject):
    def __init__(self, image_path, x, y):
        super().__init__(image_path, x, y)
        self.damage = 5
        

# step 3: create a game class
class Game:
    def __init__(self):
        self.player = None
        self.enemies = []
        self.items = []
        self.defeated = 0
        self.collected = 0
        self.start_time = pygame.time.get_ticks() #to track time (start - time)
        self.backgrounds = [
            pygame.image.load("images/backgrounds/forest.png"),
            pygame.image.load("images/backgrounds/desert.png"),
            pygame.image.load("images/backgrounds/castle.png")
        ]
        self.backgrounds = [
            pygame.transform.scale(bg, (800,600))
            for bg in self.backgrounds
        ]
        self.current_background = 0

    # setting up / choosing a background
    def set_background(self, index):
        if 0 <= index < len(self.backgrounds):
            self.current_background = index
    
    
    def spawnPlayerXY(self, x, y):
        self.player = Player(x, y)

    def spawnEnemyXY(self, x, y):
        enemy = pygame.Rect(x, y, 40, 40)
        self.enemies.append(enemy)

    def spawnGemXY(self, x, y):
        gem = pygame.Rect(x, y, 20, 20)
        self.items.append(gem)
    
    # to track time (current - start)
    def get_time_seconds(self):
        current_time = pygame.time.get_ticks()
        return (current_time - self.start_time) // 1000

    # handle collide with enemies and items
    def check_collisions(self):
        for enemy in self.enemies[:]:
            if self.player.rect.colliderect(enemy):
                self.defeated += 1
                self.enemies.remove(enemy)

        for gem in self.items[:]:
            if self.player.rect.colliderect(gem):
                self.collected += 1
                self.items.remove(gem)


# step 4: create a main game loop that will handle events, update the game state, and draw everything on the screen. This loop will run continuously until the player decides to quit the game.
game = Game()
game.spawnPlayerXY(100, 100)
game.spawnEnemyXY(300, 200)
game.spawnGemXY(400, 300)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    game.player.move(keys)
    game.check_collisions()

    screen.fill((255,255,255))
    game.player.draw()

    # Draw background 
    screen.blit(game.backgrounds[game.current_background], (0,0))

    # Display time
    time_passed = game.get_time_seconds()
    time_text = font.render(f"Time: {time_passed}s", True, (0,0,0))
    screen.blit(time_text, (10, 70))

    for enemy in game.enemies:
        pygame.draw.rect(screen, (255,0,0), enemy)

    for gem in game.items:
        pygame.draw.rect(screen, (0,255,0), gem)

    pygame.display.flip()
    clock.tick(60)