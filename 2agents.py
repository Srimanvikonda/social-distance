import pygame
import random
import math

# --- Constants ---
WIDTH, HEIGHT = 800, 600
NUM_AGENTS = 15
PLAYER_SPEED = 5
AGENT_SPEED = 2
INFECTION_RADIUS = 20
RECOVERY_TIME = 5000  # ms (5 seconds)

# --- Colors ---
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (255, 0, 0)
BLUE = (0, 100, 255)
ORANGE = (255, 165, 0)
BLACK = (0, 0, 0)

# --- Pygame Setup ---
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Infection Survival Game (2 Players)")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 40)

# --- Agent Class ---
class Agent:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.state = "healthy"
        self.infection_time = None
        self.dx = random.choice([-1, 1]) * AGENT_SPEED
        self.dy = random.choice([-1, 1]) * AGENT_SPEED

    def update(self):
        self.x += self.dx
        self.y += self.dy

        # Bounce off walls
        if self.x <= 10 or self.x >= WIDTH - 10:
            self.dx *= -1
        if self.y <= 10 or self.y >= HEIGHT - 10:
            self.dy *= -1

        # Recover after 5 seconds (only if infection_time is valid)
        if self.state == "infected" and self.infection_time is not None:
            if pygame.time.get_ticks() - self.infection_time > RECOVERY_TIME:
                self.state = "healthy"
                self.infection_time = None

    def draw(self):
        color = RED if self.state == "infected" else GREEN
        pygame.draw.circle(screen, color, (int(self.x), int(self.y)), 10)

# --- Player Class ---
class Player:
    def __init__(self, x, y, color, controls):
        self.x = x
        self.y = y
        self.color = color
        self.controls = controls
        self.alive = True

    def move(self, keys):
        if keys[self.controls["left"]]:
            self.x -= PLAYER_SPEED
        if keys[self.controls["right"]]:
            self.x += PLAYER_SPEED
        if keys[self.controls["up"]]:
            self.y -= PLAYER_SPEED
        if keys[self.controls["down"]]:
            self.y += PLAYER_SPEED

        # Keep player inside the screen
        self.x = max(10, min(WIDTH - 10, self.x))
        self.y = max(10, min(HEIGHT - 10, self.y))

    def draw(self):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), 10)

# --- Helper Function ---
def distance(a, b):
    return math.hypot(a.x - b.x, a.y - b.y)

# --- Initialize Agents ---
agents = [Agent(random.randint(50, WIDTH - 50), random.randint(50, HEIGHT - 50)) for _ in range(NUM_AGENTS)]
infected_agent = random.choice(agents)
infected_agent.state = "infected"
infected_agent.infection_time = pygame.time.get_ticks()

# --- Initialize Players ---
player1 = Player(WIDTH // 3, HEIGHT // 2, BLUE, {
    "up": pygame.K_UP,
    "down": pygame.K_DOWN,
    "left": pygame.K_LEFT,
    "right": pygame.K_RIGHT
})

player2 = Player(2 * WIDTH // 3, HEIGHT // 2, ORANGE, {            #player 2
    "up": pygame.K_w,
    "down": pygame.K_s,
    "left": pygame.K_a,
    "right": pygame.K_d
})

# --- Game Loop ---
running = True
while running:
    clock.tick(60)
    keys = pygame.key.get_pressed()

    # --- Event Handling ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # --- Update Agents ---
    for a in agents:
        a.update()

    # --- Spread Infection Among Agents ---
    for i, a in enumerate(agents):
        if a.state == "infected":
            for b in agents[i+1:]:
                if b.state == "healthy" and distance(a, b) < INFECTION_RADIUS:
                    b.state = "infected"
                    b.infection_time = pygame.time.get_ticks()

    # --- Move Players ---
    player1.move(keys)
    player2.move(keys)

    # --- Player Infection Check ---                                 
    for a in agents:
        if a.state == "infected":
            if distance(player1, a) < INFECTION_RADIUS:
                player1.alive = False
            if distance(player2, a) < INFECTION_RADIUS:
                player2.alive = False

    # --- Win/Lose Logic ---
    all_healthy = all(a.state == "healthy" for a in agents)
    if not player1.alive or not player2.alive:
        screen.fill(WHITE)
        text = font.render("You Lose! A player got infected!", True, BLACK)             
        screen.blit(text, (WIDTH//2 - 220, HEIGHT//2 - 20))
        pygame.display.flip()
        pygame.time.delay(2500)
        running = False
        continue

    if all_healthy and player1.alive and player2.alive:                                 #win logic
        screen.fill(WHITE)
        text = font.render("You Win! All agents recovered!", True, BLACK)
        screen.blit(text, (WIDTH//2 - 200, HEIGHT//2 - 20))
        pygame.display.flip()
        pygame.time.delay(2500)
        running = False
        continue

    # --- Drawing ---
    screen.fill(WHITE)   # White background
    for a in agents:
        a.draw()
    player1.draw()
    player2.draw()

    # --- Display ---
    pygame.display.flip()

pygame.quit()
