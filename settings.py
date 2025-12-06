import pygame
from os.path import join

window_width = 1280
window_height = 720

paddle_width = 40
paddle_height = 100
ball_size = 25
middle_line_color_width = 10
middle_line_color_height = window_height

middle_line_start_pos = (window_width // 2, 0)
middle_line_end_pos = (window_width // 2, 720)
middle_line_width = 4

player_1_x = window_width - 50
player_1_y = window_height // 2
player_1_start_pos = (player_1_x, player_1_y)
player_2_x = 10
player_2_y = window_height // 2
player_2_start_pos = (player_2_x, player_2_y)
ball_x = window_width // 2
ball_y = window_height // 2
ball_start_pos = (ball_x, ball_y)


player_1_speed = 500
player_2_speed = 500
#ball_speed = 450

bg_color = (0, 38, 51)
ball_color = (238, 98, 44)
paddle_1_color = (0, 150, 255)
paddle_2_color = (0, 255, 150)
middle_line_color = (173, 216, 230)

ball_pos = [window_width // 2 - 18.5, window_height // 2 - 18.5]
ball_speed = [5, 5]
ball_moving = False

ball_pos[0] += ball_speed[0]
ball_pos[1] += ball_speed[1]



