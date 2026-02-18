import pygame
import random
import sys

pygame.init()

# Configurações
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
FPS = 60
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (100, 150, 255)
GRAY = (200, 200, 200)
RED = (255, 100, 100)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Tiles Hop")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

class Tile(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((60, 60))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect(center=(x, y))
        self.is_safe = True

    def update(self):
        self.rect.y += 3
        if self.rect.y > SCREEN_HEIGHT:
            self.kill()

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((40, 40))
        self.image.fill(WHITE)
        self.rect = self.image.get_rect(center=(x, y))
        self.vel_y = 0

    def update(self):
        self.vel_y += 0.5
        self.rect.y += self.vel_y
        
        if self.rect.x < 0:
            self.rect.x = 0
        if self.rect.x > SCREEN_WIDTH - 40:
            self.rect.x = SCREEN_WIDTH - 40

    def jump(self):
        self.vel_y = -15

# Sprites
all_sprites = pygame.sprite.Group()
tiles = pygame.sprite.Group()

player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50)
all_sprites.add(player)

score = 0
game_over = False

# Gerar tiles iniciais
for i in range(8):
    tile = Tile(random.randint(30, SCREEN_WIDTH - 30), i * 75)
    all_sprites.add(tile)
    tiles.add(tile)

running = True
while running:
    clock.tick(FPS)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                player.jump()
            if event.key == pygame.K_r and game_over:
                game_over = False
                score = 0
                player.rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50)
                player.vel_y = 0
                tiles.empty()
                for i in range(8):
                    tile = Tile(random.randint(30, SCREEN_WIDTH - 30), i * 75)
                    all_sprites.add(tile)
                    tiles.add(tile)

    # Controle do teclado (esquerda/direita)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.rect.x -= 5
    if keys[pygame.K_RIGHT]:
        player.rect.x += 5

    if not game_over:
        all_sprites.update()
        
        # Gerar novos tiles
        if len(tiles) < 6:
            tile = Tile(random.randint(30, SCREEN_WIDTH - 30), -30)
            all_sprites.add(tile)
            tiles.add(tile)
        
        # Verificar colisão
        hit = pygame.sprite.spritecollide(player, tiles, False)
        if hit and player.vel_y > 0:
            player.jump()
            score += 10
        
        # Game Over
        if player.rect.y > SCREEN_HEIGHT:
            game_over = True

    # Desenho
    screen.fill(BLACK)
    all_sprites.draw(screen)
    
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))
    
    if game_over:
        game_over_text = font.render("Game Over! Pressione R", True, RED)
        screen.blit(game_over_text, (SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2))

    pygame.display.flip()

pygame.quit()
sys.exit()