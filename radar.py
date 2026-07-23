import pygame
import math
import time

from data import get_data



pygame.init()

screen_width = 800
screen_height = 600

FPS = pygame.time.Clock()

screen = pygame.display.set_mode((screen_width, screen_height))

font = pygame.font.Font(None, 36)


# Colors
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)


# Radar Origin
origin_x = screen_width/2
origin_y = screen_height

def radarOnScreen(angle, distance):
    x = distance * math.cos(math.radians(angle))
    y = distance * math.sin(math.radians(angle))

    pygame_x = origin_x + x
    pygame_y = origin_y - y

    return pygame_x, pygame_y

detections = []

run = True
while run:

    angle, distance = get_data()
    screen.fill(BLACK)
    FPS.tick(120)

    if angle is None or distance is None:
        continue


    # Radar Rings                                     Rect.(left, top, width, height)
    pygame.draw.arc(screen, (0, 255, 0), pygame.Rect(0, 200, 800, 800), 0, math.pi, 5)
    pygame.draw.arc(screen, (0, 255, 0), pygame.Rect(100, 300, 600, 600), 0, math.pi, 5)
    pygame.draw.arc(screen, (0, 255, 0), pygame.Rect(200, 400, 400, 400), 0, math.pi, 5)
    pygame.draw.arc(screen, (0, 255, 0), pygame.Rect(300, 500, 200, 200), 0, math.pi, 5)

    # Degree lines (90, 45, 135)
    pygame.draw.line(screen, GREEN, (screen_width/2, 200), (screen_width/2, screen_height), 2, )
    pygame.draw.line(screen, GREEN, (682.84, 317.157), (screen_width/2, screen_height), 2, )
    pygame.draw.line(screen, GREEN, (117.157, 317.157), (screen_width/2, screen_height), 2, )

    # Sweeping line
    if angle is not None and distance is not None:
        left_x, left_y = radarOnScreen(angle - 15, 400)
        center_x, center_y = radarOnScreen(angle, 400)
        right_x, right_y = radarOnScreen(angle + 15, 400)

        pygame.draw.line(screen, GREEN, (origin_x, origin_y), (left_x, left_y), 2)
        pygame.draw.line(screen, GREEN, (origin_x, origin_y), (right_x, right_y), 2)

    # reading data from ultrasonic sensor (red dots)
    pygame_x, pygame_y = radarOnScreen(angle, distance)
    detections.append([pygame_x, pygame_y, 255])
    if distance != -1:
        for detection in detections:
            x = detection[0]
            y = detection[1]
            alpha = detection[2]

            dot = pygame.Surface((12, 12), pygame.SRCALPHA)

            pygame.draw.circle(dot, (255, 0, 0, alpha), (8, 8), 8)

            screen.blit(dot, (int(x-8), int(y-8)))

            detection[2] -= 10
        detections = [
            detection
            for detection in detections
            if detection[2] > 0
        ]

    # Distance callouts
    text = font.render("1m", True, WHITE)
    screen.blit(text, (400, 475))

    text = font.render("2m", True, WHITE)
    screen.blit(text, (400, 375))

    text = font.render("3m", True, WHITE)
    screen.blit(text, (400, 275))

    text = font.render("4m", True, WHITE)
    screen.blit(text, (400, 175))

    text = font.render(f"Angle: {angle} degrees ", True, WHITE)
    screen.blit(text, (10, 10))

    text = font.render(f"Distance: {distance}cm ", True, WHITE)
    screen.blit(text, (10, 50))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    pygame.display.update()
pygame.quit()