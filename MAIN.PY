import pygame
import random

pygame.init()

screen_w, screen_h = 500, 500
movement_speed = 5
font_size = 72

bg = pygame.transform.scale(pygame.image.load('Supertux010.jpg'), (screen_w, screen_h))
font = pygame.font.SysFont("Times New Roman", font_size)

class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, height, width):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(pygame.Color('black'))
        pygame.draw.rect(self.image, color, pygame.Rect(0, 0, width, height))
        self.rect = self.image.get_rect()

    def move(self, x_change, y_change):
        self.rect.x = max(min(self.rect.x + x_change, screen_w - self.rect.width), 0)
        self.rect.y = max(min(self.rect.y + y_change, screen_h - self.rect.height), 0)

screen = pygame.display.set_mode((screen_w, screen_h))
pygame.display.set_caption('Sprite_collision')

all_sprites = pygame.sprite.Group()

sprite1 = Sprite(pygame.Color('black'), 20, 30)
sprite1.rect.x = random.randint(0, screen_w - sprite1.rect.width)
sprite1.rect.y = random.randint(0, screen_h - sprite1.rect.height)
all_sprites.add(sprite1)

sprite2 = Sprite(pygame.Color('red'), 20, 30)
sprite2.rect.x = random.randint(0, screen_w - sprite2.rect.width)
sprite2.rect.y = random.randint(0, screen_h - sprite2.rect.height)
all_sprites.add(sprite2)

running = True
won = False
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not won:
        keys = pygame.key.get_pressed()
        x_change = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * movement_speed
        y_change = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * movement_speed

        sprite1.move(x_change, y_change)

        if sprite1.rect.colliderect(sprite2.rect):
            all_sprites.remove(sprite2)
            won = True

    screen.blit(bg, (0, 0))
    all_sprites.draw(screen)

    if won:
        win_text = font.render("You win!", True, pygame.Color('black'))
        screen.blit(win_text, ((screen_w - win_text.get_width()) // 2,
                               (screen_h - win_text.get_height()) // 2))

    pygame.display.flip()
    clock.tick(90)

pygame.quit()
