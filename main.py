import pygame

# --- Constants ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# --- Game Setup ---
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Heist Game")

# --- Classes ---
class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface([30, 30])
        self.image.fill(WHITE)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = 5

    def move(self, keys, walls):
        original_x = self.rect.x
        original_y = self.rect.y

        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        # Check for horizontal collisions
        if pygame.sprite.spritecollide(self, walls, False):
            self.rect.x = original_x

        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed
        # Check for vertical collisions
        if pygame.sprite.spritecollide(self, walls, False):
            self.rect.y = original_y

class Wall(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(WHITE)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

class Van(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface([80, 40])
        self.image.fill((128, 128, 128)) # Gray
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

def main():
    """ Main game loop """
    van = Van(50, SCREEN_HEIGHT - 100)
    player = Player(van.rect.x + 100, van.rect.y)
    all_sprites = pygame.sprite.Group()
    all_sprites.add(player, van)

    walls = pygame.sprite.Group()
    # Bank walls
    wall1 = Wall(200, 100, 20, 300) # Left
    wall2 = Wall(200, 100, 400, 20) # Top
    wall3 = Wall(580, 100, 20, 300) # Right
    wall4 = Wall(200, 380, 400, 20) # Bottom
    walls.add(wall1, wall2, wall3, wall4)
    all_sprites.add(wall1, wall2, wall3, wall4)

    # --- Game State ---
    heist_started = False
    heist_start_time = 0
    game_over = False
    win = False
    font = pygame.font.Font(None, 36)

    running = True
    clock = pygame.time.Clock()

    while running:
        # --- Event Handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c and not heist_started:
                    # Check if player is inside the bank
                    if player.rect.x > 220 and player.rect.x < 580 and player.rect.y > 120 and player.rect.y < 380:
                        heist_started = True
                        heist_start_time = pygame.time.get_ticks()

        if not game_over:
            # --- Player Movement ---
            keys = pygame.key.get_pressed()
            player.move(keys, walls)

            # --- Game Logic ---
            if heist_started:
                # Timer
                time_since_start = pygame.time.get_ticks() - heist_start_time
                time_left = 180 - (time_since_start // 1000)
                if time_left <= 0:
                    game_over = True
                    win = False

                # Win condition
                if pygame.sprite.collide_rect(player, van):
                    game_over = True
                    win = True

        # --- Drawing ---
        screen.fill(BLACK)
        all_sprites.draw(screen)

        # Draw Timer
        if heist_started and not game_over:
            timer_text = font.render(f"Time left: {time_left}", True, WHITE)
            screen.blit(timer_text, (10, 10))

        # Draw Game Over Message
        if game_over:
            if win:
                msg = font.render("You escaped!", True, WHITE)
            else:
                msg = font.render("The cops arrived!", True, WHITE)
            msg_rect = msg.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(msg, msg_rect)


        # --- Update the screen ---
        pygame.display.flip()

        # --- Frame Rate ---
        clock.tick(60)

    pygame.quit()

if __name__ == '__main__':
    main()
