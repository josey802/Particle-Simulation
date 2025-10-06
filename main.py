import pygame
import random
import math

# Initialize Pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Particle Collision in Circle")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
COLORS = [(255, 0, 0), (0, 255, 0), (0, 150, 255), (255, 255, 0), (255, 0, 255)]

# Circle setup
CENTER = (WIDTH // 2, HEIGHT // 2)
RADIUS = 300

# Ball class
class Ball:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.radius = 4
        self.color = color
        
        # Each ball starts with random direction and speed
        self.angle = random.uniform(0, 2 * math.pi)
        self.speed = random.uniform(2, 10)  # random speed range
        self.vx = math.cos(self.angle) * self.speed
        self.vy = math.sin(self.angle) * self.speed

    def update(self):
        # Random jitter for gas-like motion
        self.vx += random.uniform(-0.1, 0.1)
        self.vy += random.uniform(-0.1, 0.1)

        self.x += self.vx
        self.y += self.vy

        # Distance from center
        dx = self.x - CENTER[0]
        dy = self.y - CENTER[1]
        dist = math.sqrt(dx ** 2 + dy ** 2)

        # Bounce off boundary
        if dist + self.radius >= RADIUS:
            nx = dx / dist
            ny = dy / dist
            dot = self.vx * nx + self.vy * ny
            self.vx -= 2 * dot * nx
            self.vy -= 2 * dot * ny
            return True
        return False

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.radius)


# Game loop
balls = [Ball(*CENTER, random.choice(COLORS))]
clock = pygame.time.Clock()
running = True

while running:
    clock.tick(60)
    screen.fill(BLACK)

    # Draw main circle
    pygame.draw.circle(screen, WHITE, CENTER, RADIUS, 2)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Update and draw all balls
    new_ball_needed = False
    for ball in balls:
        if ball.update():
            new_ball_needed = True
        ball.draw(screen)

    # Spawn new ball from center when any hits the edge
    if new_ball_needed and len(balls) < 1000:
        balls.append(Ball(*CENTER, random.choice(COLORS)))

    pygame.display.flip()

pygame.quit()
