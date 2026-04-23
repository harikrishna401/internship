##import pygame
##pygame.init()
##
### Create window
##screen = pygame.display.set_mode((1000, 700))
##pygame.display.set_caption("Intern Game Window")
##
### Background color (Blue - not black)
##bg_color = (50, 150, 200)
##
##running = True
##while running:
##    screen.fill(bg_color)
##
##    for event in pygame.event.get():
##        if event.type == pygame.QUIT:
##            running = False
##
##    pygame.display.update()
##
##pygame.quit()
##import pygame
##pygame.init()
##
##screen = pygame.display.set_mode((800, 600))
##pygame.display.set_caption("Shape Playground")
##
##WHITE = (255, 255, 255)
##RED = (255, 0, 0)
##BLUE = (0, 0, 255)
##GREEN = (0, 255, 0)
##
##running = True
##while running:
##    screen.fill(WHITE)
##
##    # Rectangle
##    pygame.draw.rect(screen, RED, (100, 100, 200, 100))
##
##    # Circle
##    pygame.draw.circle(screen, BLUE, (500, 150), 70)
##
##    # Square
##    pygame.draw.rect(screen, GREEN, (300, 350, 150, 150))
##
##    for event in pygame.event.get():
##        if event.type == pygame.QUIT:
##            running = False
##
##    pygame.display.update()
##
##pygame.quit()


##import pygame
##pygame.init()
##
##screen = pygame.display.set_mode((600, 400))
##pygame.display.set_caption("Key Detection")
##
##running = True
##while running:
##    for event in pygame.event.get():
##        if event.type == pygame.QUIT:
##            running = False
##
##        if event.type == pygame.KEYDOWN:
##            if event.key == pygame.K_LEFT:
##                print("Moving Backward")
##            elif event.key == pygame.K_RIGHT:
##                print("Moving Forward")
##            elif event.key == pygame.K_UP:
##                print("Jump")
##            elif event.key == pygame.K_DOWN:
##                print("Crouch")
##
##pygame.quit()
##
##import pygame
##pygame.init()
##pygame.mixer.init()
##
##screen = pygame.display.set_mode((600, 400))
##pygame.display.set_caption("Sound Player")
##
##GRAY = (150, 150, 150)
##font = pygame.font.Font(None, 50)
##
##sound = pygame.mixer.Sound("game_over.wav")
##sound.play()
##
##running = True
##while running:
##    screen.fill(GRAY)
##
##    text = font.render("Playing...", True, (0, 0, 0))
##    screen.blit(text, (200, 180))
##
##    for event in pygame.event.get():
##        if event.type == pygame.QUIT:
##            running = False
##
##    pygame.display.update()
##
##pygame.quit()

##import pygame
##pygame.init()
##
##screen = pygame.display.set_mode((800, 600))
##pygame.display.set_caption("Custom Text")
##
##GREEN = (0, 255, 0)
##font = pygame.font.Font(None, 60)
##
##running = True
##while running:
##    screen.fill((0, 0, 0))
##
##    text1 = font.render("Harikrishna", True, GREEN)
##    text2 = font.render("Internship", True, GREEN)
##
##    screen.blit(text1, (200, 250))
##    screen.blit(text2, (200, 320))
##
##    for event in pygame.event.get():
##        if event.type == pygame.QUIT:
##            running = False
##
##    pygame.display.update()
##
##pygame.quit()

##import pygame
##pygame.init()
##pygame.mixer.init()
##
##screen = pygame.display.set_mode((800, 600))
##pygame.display.set_caption("Multi Sound Player")
##
##WHITE = (255, 255, 255)
##RED = (255, 0, 0)
##
### Load sounds
##audio1 = pygame.mixer.Sound("subway_surfers.mp3.mpeg")
##game_over = pygame.mixer.Sound("game_over.wav")
##
##pygame.mixer.music.load("glass_breaking.mp3.mpeg")
##
### Play sounds
##audio1.play(loops=4)      # 5 times (0 + 4 loops)
##game_over.play()          # once
##pygame.mixer.music.play(-1)  # forever
##
##running = True
##while running:
##    screen.fill(WHITE)
##
##    pygame.draw.circle(screen, RED, (400, 300), 60)
##
##    for event in pygame.event.get():
##        if event.type == pygame.QUIT:
##            running = False
##
##    pygame.display.update()
##
##pygame.quit()

import pygame
pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mini Game")

WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

x = 400
y = 300
speed = 5

font = pygame.font.Font(None, 40)
jump_sound = pygame.mixer.Sound("game_over.wav")

running = True
while running:
    screen.fill(WHITE)

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        x -= speed
    if keys[pygame.K_RIGHT]:
        x += speed
    if keys[pygame.K_UP]:
        y -= speed
        jump_sound.play()

    pygame.draw.circle(screen, BLUE, (x, y), 40)

    text = font.render("Move with Arrow Keys", True, (0, 0, 0))
    screen.blit(text, (250, 50))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.update()

pygame.quit()
