# import pygame
# import random
# import math
# import sys
# import time

# # Initialize Pygame
# pygame.init()

# # Window settings
# WIDTH, HEIGHT = 800, 600
# WIN = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Avoid the Infection Game")

# # Colors
# HEALTHY_COLOR = (0, 255, 0)
# INFECTED_COLOR = (255, 0, 0)
# PLAYER_COLOR = (0, 0, 255)
# BG_COLOR = (25, 25, 25)
# TEXT_COLOR = (255, 255, 255)

# # Game constants
# AGENT_COUNT = 20
# AGENT_RADIUS = 10
# PLAYER_RADIUS = 12
# AGENT_SPEED = 2
# PLAYER_SPEED = 4
# INFECTION_RADIUS = 18
# RECOVERY_TIME = 5  # seconds

# font = pygame.font.SysFont("arial", 28)

# # ----------- CLASSES -----------

# class Agent:
#     def __init__(self, x, y, infected=False):
#         self.x = x
#         self.y = y
#         self.vx = random.choice([-AGENT_SPEED, AGENT_SPEED])
#         self.vy = random.choice([-AGENT_SPEED, AGENT_SPEED])
#         self.infected = infected
#         self.infection_start = time.time() if infected else None

#     def move(self):
#         self.x += self.vx
#         self.y += self.vy

#         # Bounce off walls
#         if self.x <= AGENT_RADIUS or self.x >= WIDTH - AGENT_RADIUS:
#             self.vx *= -1
#         if self.y <= AGENT_RADIUS or self.y >= HEIGHT - AGENT_RADIUS:
#             self.vy *= -1

#     def update_infection(self):
#         if self.infected and self.infection_start:
#             if time.time() - self.infection_start >= RECOVERY_TIME:
#                 self.infected = False
#                 self.infection_start = None

#     def draw(self, win):
#         color = INFECTED_COLOR if self.infected else HEALTHY_COLOR
#         pygame.draw.circle(win, color, (int(self.x), int(self.y)), AGENT_RADIUS)

# class Player:
#     def __init__(self):
#         self.x = WIDTH // 2
#         self.y = HEIGHT // 2
#         self.speed = PLAYER_SPEED
#         self.alive = True

#     def move(self, keys):
#         if keys[pygame.K_LEFT] and self.x > PLAYER_RADIUS:
#             self.x -= self.speed
#         if keys[pygame.K_RIGHT] and self.x < WIDTH - PLAYER_RADIUS:
#             self.x += self.speed
#         if keys[pygame.K_UP] and self.y > PLAYER_RADIUS:
#             self.y -= self.speed
#         if keys[pygame.K_DOWN] and self.y < HEIGHT - PLAYER_RADIUS:
#             self.y += self.speed

#     def draw(self, win):
#         color = PLAYER_COLOR if self.alive else (150, 0, 0)
#         pygame.draw.circle(win, color, (int(self.x), int(self.y)), PLAYER_RADIUS)

# # ----------- HELPER FUNCTIONS -----------

# def distance(a, b):
#     return math.hypot(a.x - b.x, a.y - b.y)

# def draw_text(text, color, y_offset=0):
#     txt = font.render(text, True, color)
#     WIN.blit(txt, (WIDTH//2 - txt.get_width()//2, HEIGHT//2 - txt.get_height()//2 + y_offset))

# # ----------- SETUP -----------

# agents = [Agent(random.randint(50, WIDTH-50), random.randint(50, HEIGHT-50)) for _ in range(AGENT_COUNT)]
# random.choice(agents).infected = True
# for a in agents:
#     if a.infected:
#         a.infection_start = time.time()

# player = Player()
# clock = pygame.time.Clock()
# running = True
# game_over = False
# won = False

# # ----------- SCORE VARIABLES -----------
# score = 0
# high_score = 0
# score_start_time = time.time()

# # ----------- MAIN LOOP -----------

# while running:
#     clock.tick(60)
#     WIN.fill(BG_COLOR)

#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             pygame.quit()
#             sys.exit()

#     keys = pygame.key.get_pressed()

#     if not game_over:
#         player.move(keys)

#         # Move and update agents
#         for agent in agents:
#             agent.move()
#             agent.update_infection()

#             # Infection spread between agents
#             for other in agents:
#                 if agent != other and distance(agent, other) < INFECTION_RADIUS:
#                     if agent.infected or other.infected:
#                         if not agent.infected:
#                             agent.infected = True
#                             agent.infection_start = time.time()
#                         if not other.infected:
#                             other.infected = True
#                             other.infection_start = time.time()

#             # Player contact check → Lose
#             if distance(player, agent) < INFECTION_RADIUS and agent.infected:
#                 player.alive = False
#                 game_over = True
#                 won = False

#         # Draw everything
#         for agent in agents:
#             agent.draw(WIN)
#         player.draw(WIN)

#         # Update score
#         score = int(time.time() - score_start_time)
#         if score > high_score:
#             high_score = score

#         # Display score & high score during gameplay
#         score_text = font.render(f"Score: {score}", True, TEXT_COLOR)
#         high_score_text = font.render(f"High Score: {high_score}", True, TEXT_COLOR)
#         WIN.blit(score_text, (10, 10))
#         WIN.blit(high_score_text, (10, 40))

#         # Check win condition
#         infected_agents = [a for a in agents if a.infected]
#         if not infected_agents and player.alive:
#             game_over = True
#             won = True

#     else:
#         # Game over screen
#         if won:
#             draw_text("YOU WON 🏆", (0, 255, 0))
#         else:
#             draw_text("YOU LOST 😷", (255, 50, 50))

#         # Show final score and high score
#         draw_text(f"Your Score: {score}", TEXT_COLOR, 50)
#         draw_text(f"High Score: {high_score}", TEXT_COLOR, 100)
#         draw_text("Press R to Restart or Q to Quit", TEXT_COLOR, 150)

#         # Restart game
#         if keys[pygame.K_r]:
#             agents = [Agent(random.randint(50, WIDTH-50), random.randint(50, HEIGHT-50)) for _ in range(AGENT_COUNT)]
#             random.choice(agents).infected = True
#             for a in agents:
#                 if a.infected:
#                     a.infection_start = time.time()
#             player = Player()
#             game_over = False
#             won = False
#             score = 0
#             score_start_time = time.time()  # Reset score timer

#         # Quit game
#         if keys[pygame.K_q]:
#             pygame.quit()
#             sys.exit()

#     pygame.display.update()
