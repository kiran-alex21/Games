import pygame

# Initiate pygame
pygame.init()
WIDTH, HEIGHT = 1000, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
running = True

# Set variables
x, y = WIDTH // 2, HEIGHT // 2
speed = 3
colours = [
    (199, 34, 34), (199, 119, 34), (199, 191, 34),
    (42, 199, 34), (34, 48, 199), (117, 34, 199),
    (171, 34, 199)
    ]  # Rainbow in order
colour_index = 0

# Fill background
screen.fill((175, 187, 224))

while running:
    for event in pygame.event.get():
        # Close button detection
        if event.type == pygame.QUIT:
            running = False
        # Clear and colour change logic
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                screen.fill((175, 187, 224))
            if event.key == pygame.K_SPACE:
                colour_index = colour_index + 1
                if colour_index > (len(colours) - 1):
                    colour_index = 0

    # Movement controls
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        x-= speed
    if keys[pygame.K_RIGHT]:
        x+= speed
    if keys[pygame.K_UP]:
        y-= speed
    if keys[pygame.K_DOWN]:
        y+= speed
    
    # Keep pen on-screen
    if x > WIDTH:
        x = WIDTH - 5
    if x < 5:
        x = 5
    if y > HEIGHT:
        y = HEIGHT - 5
    if y < 5:
        y = 5
    
    # Draw the pen each frame
    pygame.draw.circle(screen, colours[colour_index], (x, y), 5)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()