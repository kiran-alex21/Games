import pygame
import random
import os

# Function to get random apple placement
def getApples(num) -> list[tuple[int, int]]: 
    apples = []
    for i in range(num):
        x = random.randrange(0, WIDTH, snakeWidth) + 2
        y = random.randrange(0, HEIGHT, snakeWidth) + 2
        applePos = (x, y)
        apples.append(applePos)
    return apples

##Set directory
script_dir = os.path.dirname(os.path.abspath(__file__))

# Pygame setup
pygame.init()
WIDTH, HEIGHT = 500, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED)
logo = pygame.image.load(os.path.join(script_dir, "snakeLogo.png")).convert()
pygame.display.set_icon(logo)
clock = pygame.time.Clock()
font = pygame.font.SysFont("Atkinson Hyperlegible Next", 20)

# Game Variables
running = True
state = "playing"
score = 0
textColour = (26, 26, 26)

# Snake variables
snakeColour = (107, 255, 87)  # Green
snakeWidth = 20
snakeX = (WIDTH // 2 // snakeWidth) * snakeWidth
snakeY = (HEIGHT // 2 // snakeWidth) * snakeWidth
snakeBody = [(snakeX, snakeY)]
snakeHeadUImg = pygame.image.load(os.path.join(script_dir, "snakeHeadU.png")).convert()
snakeHeadDImg = pygame.image.load(os.path.join(script_dir, "snakeHeadD.png")).convert()
snakeHeadLImg = pygame.image.load(os.path.join(script_dir, "snakeHeadL.png")).convert()
snakeHeadRImg = pygame.image.load(os.path.join(script_dir, "snakeHeadR.png")).convert()
direction = "right"
moveDelay = 150  # milliseconds
lastMoveTime = pygame.time.get_ticks()

# Apple variables
appleColour = (199, 34, 34)  # Red
appleSize = (16, 16)
ateFood = False
numApples = 1
currentApples = getApples(numApples)
applePos = currentApples[0]
apple = pygame.Rect(applePos, appleSize)

# Main loop
while running:
    screen.fill((72, 76, 89))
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
                    # Reset Game variables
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

            # Wrap snake round screen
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
                applePos = currentApples[0]
                # Increase apples
                if score <= 10:
                    currentApples = getApples(numApples)
                elif score > 10 and score <= 15:
                    numApples = 3
                    if score - 10 % 3 == 0:
                        currentApples = getApples(numApples)
                    else:
                        currentApples.remove(applePos)  # Remove as eaten
                elif score > 15:
                    numApples = 5
                    if score - 15 % 5 == 0:
                        currentApples = getApples(numApples)
                    else:
                        currentApples.remove(applePos)  # Remove as eaten
                # Increse size and reset apples
                score += 1
            else:
                snakeBody.pop()  # remove last block

        # Print apples
        for segmentX, segmentY in currentApples:
            pygame.draw.rect(screen, appleColour, ((segmentX, segmentY), (appleSize)))
        
        # Draw snake
        for i, sqr in enumerate(snakeBody):
            if i == 0:  # Draw head using image
                headRect = pygame.Rect(sqr, (snakeWidth, snakeWidth))
                # Change head to reflect direction
                if direction == "up":
                    screen.blit(snakeHeadUImg, headRect)
                elif direction == "down":
                    screen.blit(snakeHeadDImg, headRect)
                elif direction == "left":
                    screen.blit(snakeHeadLImg, headRect)
                elif direction == "right":
                    screen.blit(snakeHeadRImg, headRect)
            else:
                pygame.draw.rect(screen, snakeColour, (sqr, (snakeWidth, snakeWidth)))  # Draw snake body
        
        # Check if ate self
        for i, sqr in enumerate(snakeBody[1:]):
            body = pygame.Rect(sqr, (snakeWidth, snakeWidth))
            if headRect.colliderect(body):
                state = "game over"
        
        # Check if apple eaten
        for sqr in currentApples:
            apple = pygame.Rect(sqr, appleSize)
            applePos = sqr
            if headRect.colliderect(apple):
                ateFood=True
                break
            else:
                ateFood = False
    
    # Display pause screen with current score
    elif state =="paused":
        screen.fill((168, 140, 74))
        pauseScore = f"Current Score: {score}"
        pauseContinue = "Press space to continue"
        scoreText = font.render(pauseScore, True, textColour)
        continueText = font.render(pauseContinue, True, textColour)
        scoreRect = scoreText.get_rect(center=(WIDTH//2, HEIGHT //2 - 15))
        continueRect = continueText.get_rect(center=(WIDTH//2, HEIGHT //2 + 15))
        screen.blit(scoreText, scoreRect)
        screen.blit(continueText, continueRect)
    
    # Display Game over screen with final score
    elif state == "game over":
        screen.fill((168, 140, 74))
        loseMessage = "Oh no! You ate yourself!"
        scoreMessage = f"Final Score: {score}"
        restartMessage = "Press space to restart"
        loseText = font.render(loseMessage, True, textColour)
        scoreText = font.render(scoreMessage, True, textColour)
        restartText = font.render(restartMessage, True, textColour)
        loseRect = loseText.get_rect(center=(WIDTH//2, HEIGHT //2 - 30))
        scoreRect = scoreText.get_rect(center=(WIDTH//2, HEIGHT //2))
        restartRect = restartText.get_rect(center=(WIDTH//2, HEIGHT //2 + 30))
        screen.blit(loseText, loseRect)
        screen.blit(scoreText, scoreRect)
        screen.blit(restartText, restartRect)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()