import pygame, sys, random
from settings import *

pygame.init()


def game_over_1_wins(screen):
    screen.fill((0,38,51))
    font_1 = pygame.font.Font(None, 74)
    text_1 = font_1.render("Player 1 Wins!" , True, (0,0,0))
    text_rect_1 = text_1.get_rect(center = (window_width // 2, window_height // 2))
    font_1_2 = pygame.font.Font(None, 74)
    text_1_space = font_1_2.render("Hit SPACE to play again!", True, (0,0,0))
    text_1_space_rect = text_1_space.get_rect(center = (window_width // 2, (window_height // 2) + 50))
    screen.blit(text_1, text_rect_1)
    screen.blit(text_1_space, text_1_space_rect)
    pygame.display.flip()

    overing = True
    while overing:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    overing = False


def game_over_2_wins(screen):
    screen.fill((0, 38, 51))
    font_2 = pygame.font.Font(None, 74)
    text_2 = font_2.render("Player 2 Wins!", True, (0, 0, 0))
    text_rect_2 = text_2.get_rect(center=(window_width // 2, window_height // 2))
    font_2_2 = pygame.font.Font(None, 74)
    text_2_space = font_2_2.render("Hit SPACE to play again!", True, (0, 0, 0))
    text_2_space_rect = text_2_space.get_rect(center=(window_width // 2, (window_height // 2) + 50))
    screen.blit(text_2, text_rect_2)
    screen.blit(text_2_space, text_2_space_rect)
    pygame.display.flip()

    overing = True
    while overing:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    overing = False


screen = pygame.display.set_mode((window_width, window_height))

player_1_rect = pygame.Rect(*player_1_start_pos, paddle_width, paddle_height)
player_2_rect = pygame.Rect(*player_2_start_pos, paddle_width, paddle_height)
ball_rect = pygame.Rect(int(ball_pos[0] - ball_size), int(ball_pos[1] - ball_size), ball_size*2, ball_size*2)

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    ball_moving = True
    if keys[pygame.K_w] and player_2_rect.top > 0:
        player_2_rect.y -= 5
    if keys[pygame.K_s] and player_2_rect.bottom < window_height:
        player_2_rect.y += 5
    if keys[pygame.K_UP] and player_1_rect.top > 0:
        player_1_rect.y -= 5
    if keys[pygame.K_DOWN] and player_1_rect.bottom < window_height:
        player_1_rect.y += 5


    screen.fill(bg_color)
    pygame.draw.rect(screen, paddle_1_color, player_1_rect)
    pygame.draw.rect(screen, paddle_2_color, player_2_rect)
    pygame.draw.line(screen, middle_line_color, middle_line_start_pos, middle_line_end_pos, middle_line_width + 6)

    if ball_moving:
        ball_pos[0] += ball_speed[0]
        ball_pos[1] += ball_speed[1]

        if ball_pos[1] - ball_size < 0 or ball_pos[1] + ball_size > window_height:
            ball_speed[1] *= -1

        ball_rect = pygame.Rect(int(ball_pos[0] - ball_size), int(ball_pos[1] - ball_size), ball_size*2, ball_size*2)

        if ball_pos[0] + ball_size < 0:
            ball_moving = False
            game_over_2_wins(screen)

            ball_pos[0] = window_width // 2
            ball_pos[1] = window_height // 2
            ball_speed[0] = 5 * random.choice([-1, 1])
            ball_speed[1] = 5 * random.choice([-1, 1])
            player_1_rect.y = player_1_start_pos[1]
            player_2_rect.y = player_2_start_pos[1]

        elif ball_pos[0] + ball_size > window_width:
            ball_moving = False
            game_over_1_wins(screen)

            ball_pos[0] = window_width // 2
            ball_pos[1] = window_height // 2
            ball_speed[0] = 5 * random.choice([-1, 1])
            ball_speed[1] = 5 * random.choice([-1, 1])
            player_1_rect.y = player_1_start_pos[1]
            player_2_rect.y = player_2_start_pos[1]

        if ball_rect.colliderect(player_1_rect) or ball_rect.colliderect(player_2_rect):
            ball_speed[0] *= -1

    pygame.draw.circle(screen, ball_color, (int(ball_pos[0]), int(ball_pos[1])), ball_size )

    pygame.display.flip()
    clock.tick(60)


