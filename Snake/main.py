import pygame
import random

# Function to get random apple placement
def getApples(num) -> list[tuple[int, int]]: 
    apples = []
    for i in range(num):
        x = random.randrange(0, WIDTH, snakeWidth) + 2
        y = random.randrange(0, HEIGHT, snakeWidth) + 2
        applePos = (x, y)
        apples.append(applePos)
    return apples

# Pygame setup
pygame.init()
WIDTH, HEIGHT = 500, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
font = pygame.font.SysFont("Atkinson Hyperlegible Next", 20)

# Game Variables
running = True
state = "playing"
score = 0
textColour = (26, 26, 26)

# Snake variables
snakeColour = (42, 199, 34)  # Green
snakeWidth = 20
snakeX = (WIDTH // 2 // snakeWidth) * snakeWidth
snakeY = (HEIGHT // 2 // snakeWidth) * snakeWidth
snakeBody = [(snakeX, snakeY)]
direction = "right"
moveDelay = 200  # milliseconds
lastMoveTime = pygame.time.get_ticks()

# Apple variables
appleColour = (199, 34, 34)  # Red
appleSize = (16, 16)
ateFood = False
numApples = 1
currentApples = getApples(numApples)

# Main loop
while running:
    screen.fill((175, 187, 224))
    for event in pygame.event.get():
        # Close button detection
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if state == "playing":
                    state = "paused"
                elif state == "paused":
                    state = "playing"
                elif state == "game over":
                    score = 0
                    snakeX = (WIDTH // 2 // snakeWidth) * snakeWidth
                    snakeY = (HEIGHT // 2 // snakeWidth) * snakeWidth
                    snakeBody = [(snakeX, snakeY)]
                    direction = "right"
                    numApples = 1
                    currentApples = getApples(numApples)
                    state = "playing"
            if state == "playing":
                # Movement control registery
                if event.key == pygame.K_LEFT and direction != "right":
                    direction = "left"
                elif event.key == pygame.K_RIGHT and direction != "left":
                    direction = "right"
                elif event.key == pygame.K_UP and direction != "down":
                    direction = "up"
                elif event.key == pygame.K_DOWN and direction != "up":
                    direction = "down"
    if state == "playing":
        # Check move delay and compute moves
        currentTime = pygame.time.get_ticks()
        if currentTime - lastMoveTime >= moveDelay:
            lastMoveTime = currentTime

            # Compute snake head position
            headX, headY = snakeBody[0]
            if direction == "up":
                headY -= snakeWidth
            elif direction == "down":
                headY += snakeWidth
            elif direction == "left":
                headX -= snakeWidth
            elif direction == "right":
                headX += snakeWidth

            if headX < 0:
                headX = WIDTH - snakeWidth
            elif headX >= WIDTH:
                headX = 0
            if headY < 0:
                headY = HEIGHT - snakeWidth
            elif headY >= HEIGHT:
                headY = 0

            # Add the new head position to the front
            snakeBody.insert(0, (headX, headY))

            if ateFood:
                # Increse size and reset apples
                currentApples = getApples(numApples)
                score += 1
            else:
                snakeBody.pop()  # remove last block

        # Print apples
        for segmentX, segmentY in currentApples:
            pygame.draw.rect(screen, appleColour, ((segmentX, segmentY), (appleSize)))
        
        # Draw snake
        for segmentX, segmentY in snakeBody:
            pygame.draw.rect(screen, snakeColour, (segmentX, segmentY, snakeWidth, snakeWidth))

        head = pygame.Rect(snakeBody[0], (snakeWidth, snakeWidth))
        for i, sqr in enumerate(snakeBody[1:]):
            body = pygame.Rect(sqr, (snakeWidth, snakeWidth))
            if head.colliderect(body):
                state = "game over"
        
        # Check if apple eaten
        for sqr in currentApples:
            apple = pygame.Rect(sqr, appleSize)
            if head.colliderect(apple):
                ateFood=True
            else:
                ateFood = False
    elif state =="paused":
        screen.fill((168, 140, 74))
        pauseMessage = f"Current Score: {score} \nPress space to continue"
        messageText = font.render(pauseMessage, True, textColour)
        messageRect = messageText.get_rect(center=(WIDTH//2, HEIGHT //2))
        screen.blit(messageText, messageRect)
    elif state == "game over":
        screen.fill((168, 140, 74))
        loseMessage = f"You Lose! \nFinal Score: {score} \nPress space to restart"
        messageText = font.render(loseMessage, True, textColour)
        messageRect = messageText.get_rect(center=(WIDTH//2, HEIGHT //2))
        screen.blit(messageText, messageRect)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
