import pygame
import random

pygame.init()

# Screen settings
SCREEN_W, SCREEN_H = 500, 500
screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
pygame.display.set_caption("Custom Event - Color Change")

# Clock
clock = pygame.time.Clock()

# Load background
bg = pygame.transform.scale(
    pygame.image.load("Supertux010.jpg"),
    (SCREEN_W, SCREEN_H)
)

# Custom event
CHANGE_COLOR_EVENT = pygame.USEREVENT + 1

# Sprite class
class Player(pygame.sprite.Sprite):
    def __init__(self, color, x, y):
        super().__init__()
        self.image = pygame.Surface((30, 20))
        self.color = color
        self.image.fill(self.color)
        self.rect = self.image.get_rect(topleft=(x, y))

    def move(self, dx, dy):
        self.rect.x = max(0, min(self.rect.x + dx, SCREEN_W - self.rect.width))
        self.rect.y = max(0, min(self.rect.y + dy, SCREEN_H - self.rect.height))

    def change_color(self):
        self.color = (
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255),
        )
        self.image.fill(self.color)

# Create sprites
player1 = Player((0, 0, 0), 100, 200)
player2 = Player((255, 0, 0), 300, 200)

all_sprites = pygame.sprite.Group(player1, player2)

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Handle custom event
        if event.type == CHANGE_COLOR_EVENT:
            player1.change_color()
            player2.change_color()

    keys = pygame.key.get_pressed()

    # Player 1 controls (Arrow keys)
    p1_dx = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * 5
    p1_dy = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * 5
    player1.move(p1_dx, p1_dy)

    # Player 2 controls (WASD)
    p2_dx = (keys[pygame.K_d] - keys[pygame.K_a]) * 5
    p2_dy = (keys[pygame.K_s] - keys[pygame.K_w]) * 5
    player2.move(p2_dx, p2_dy)

    # Collision triggers custom event
    if pygame.sprite.collide_rect(player1, player2):
        pygame.event.post(pygame.event.Event(CHANGE_COLOR_EVENT))

    # Draw
    screen.blit(bg, (0, 0))
    all_sprites.draw(screen)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
