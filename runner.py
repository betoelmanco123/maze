import pygame
import os
import time

from maze import (
    get_current,
    get_winning_position,
    BFS,
    clean_maze,
    DFS,
    A_star,
    dijka,
    create_maze_v2,
    longest_path,
    complete_clean_maze,
)

HEIGHT = 750
WIDTH = 1200
running = True


os.environ["SDL_VIDEO_WINDOW_POS"] = "100,100"
pygame.init()

BOARD_SIZE = HEIGHT * 0.96
# screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maze")

# blue color
BLUE_COLOR = (30, 30, 60)
BLUE_BTN_COLOR = (10, 30, 90)


WALL_COLOR = (120, 120, 120)
END_COLOR = (220, 60, 60)
START_COLOR = (60, 180, 60)
CLEAR_COLOR = (255, 140, 0)

# white

WHITE_COLOR = (255, 255, 255)

# font
font = pygame.font.SysFont(None, 36)

# state
states = [[[0 for x in range(12)] for _ in range(12)]]
states[0][10][6] = 2
states[0][0][6] = 3


avaiable_sizes = [ 8, 16,24]


goal = (0, 6)

# real board
board = pygame.Rect(WIDTH * 0.02, HEIGHT * 0.02, BOARD_SIZE, BOARD_SIZE)
clock = pygame.time.Clock()

# values
end = False
wall = False
start = False

# wall btn
btn_wall = pygame.Rect(BOARD_SIZE + 70, 25, 175, 75)
wall_tex = font.render("Wall", True, WHITE_COLOR)
text_wall = wall_tex.get_rect(center=btn_wall.center)

# clear btn
btn_clear = pygame.Rect(BOARD_SIZE + 250, 25, 175, 75)
clear_tex = font.render("Clear", True, WHITE_COLOR)
text_clear = clear_tex.get_rect(center=btn_clear.center)

# start btn
btn_start = pygame.Rect(BOARD_SIZE + 250, 125, 175, 75)
start_tex = font.render("Start", True, WHITE_COLOR)
text_start = start_tex.get_rect(center=btn_start.center)

# end btn
btn_end = pygame.Rect(BOARD_SIZE + 70, 125, 175, 75)
end_tex = font.render("Goal", True, WHITE_COLOR)
text_end = end_tex.get_rect(center=btn_end.center)

# play btn BFS
btn_play = pygame.Rect(BOARD_SIZE + 70, 370, 175, 75)
BFS_tex = font.render("BFS", True, WHITE_COLOR)
text_BFS = BFS_tex.get_rect(center=btn_play.center)

# play btn DFS
btn_play_DFS = pygame.Rect(BOARD_SIZE + 250, 370, 175, 75)
DFS_tex = font.render("DFS", True, WHITE_COLOR)
text_DFS = DFS_tex.get_rect(center=btn_play_DFS.center)

# play btn A star
btn_play_A = pygame.Rect(BOARD_SIZE + 250, 270, 175, 75)
A_tex = font.render("A*", True, WHITE_COLOR)
text_A = A_tex.get_rect(center=btn_play_A.center)


# play btn dkj
btn_play_dijk = pygame.Rect(BOARD_SIZE + 70, 270, 175, 75)
dijk_tex = font.render("Dijkstra", True, WHITE_COLOR)
text_dijk = dijk_tex.get_rect(center=btn_play_dijk.center)

# worst path
btn_play_worst = pygame.Rect(BOARD_SIZE + 70, 470, 350, 75)
worst_tex = font.render("Worst path", True, WHITE_COLOR)
text_worst = worst_tex.get_rect(center=btn_play_worst.center)

# btn_clear = pygame.Rect(BOARD_SIZE + 100, 500, 300, 200)

# size buttons
buttons_storage = list()
buttons_text = list()

for i in range(3):

    temp = pygame.Rect(BOARD_SIZE - 10 + 105 * (i + 1), 510 + 105 , 100, 100)
    buttons_storage.append(temp)
    value = i
    number_text = f"{avaiable_sizes[value]}X{avaiable_sizes[value]}"
    temp_tex = font.render(number_text, True, (255, 255, 255))
    text_temp = temp_tex.get_rect(center=temp.center)
    buttons_text.append((temp_tex, text_temp))


size = 12
box_size = 5 * size
move_delay = 80  # ms
last_move = 0
while running:
    try:
        x, y = get_current(states[0])
    except:
        pass
    box_size = BOARD_SIZE // size

    now = pygame.time.get_ticks()
    if now - last_move > move_delay:
        # A → izquierda
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            if 1 <= y and states[0][x][y - 1] != 1 and states[0][x][y - 1] != 3:
                states[0][x][y] = 0
                states[0][x][y - 1] = 2

        # D → derecha
        elif keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            if y < len(states[0]) - 1 and states[0][x][y + 1] != 1 and states[0][x][y + 1] != 3:
                states[0][x][y] = 0
                states[0][x][y + 1] = 2

        # S → abajo
        elif keys[pygame.K_s] or keys[pygame.K_DOWN]:
            if x < len(states[0]) - 1 and states[0][x + 1][y] != 1 and states[0][x + 1][y] != 3:
                states[0][x][y] = 0
                states[0][x + 1][y] = 2

        # W → arriba
        elif keys[pygame.K_w] or keys[pygame.K_UP]:
            if 1 <= x and states[0][x - 1][y] != 1 and states[0][x - 1][y] != 3:
                states[0][x][y] = 0
                states[0][x - 1][y] = 2
        # aquí va el bloque de movimiento
        last_move = now

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            pos = event.pos
            x, y = pos

            if (
                WIDTH * 0.02 < x < WIDTH * 0.02 + BOARD_SIZE
                and HEIGHT * 0.02 < y < HEIGHT * 0.02 + BOARD_SIZE
            ):
                c_y = int((x - WIDTH * 0.02) // box_size)
                c_x = int((y - HEIGHT * 0.02) // box_size)
                if event.button == 1:
                    if wall:
                        states[0][c_x][c_y] = 1
                    elif start:
                        if get_current(states[0]) is not None:
                            d, f = get_current(states[0])
                            states[0][d][f] = 0
                        states[0][c_x][c_y] = 2
                    elif end:
                        if get_winning_position(states[0]) is not None:
                            d, f = get_winning_position(states[0])
                            states[0][d][f] = 0
                        states[0][c_x][c_y] = 3
                elif event.button == 3:
                    chosed = states[0][c_x][c_y]
                    if not chosed == 3 and not chosed == 2:
                        states[0][c_x][c_y] = 0
            elif btn_wall.collidepoint(pos):
                start = False
                end = False
                wall = True
            elif btn_start.collidepoint(pos):
                end = False
                start = True
                wall = False
            elif btn_end.collidepoint(pos):
                end = True
                start = False
                wall = False
            elif btn_play.collidepoint(pos):
                states = [clean_maze(states[-1])]
                try:
                    states = BFS(states[-1])
                except:
                    print("cant reproduce without end and start")

                
            elif btn_play_DFS.collidepoint(pos):
                states = [clean_maze(states[-1])]
                try:
                    states = DFS(states[-1])
                except:
                    print("cant reproduce without end and start")
            elif btn_play_A.collidepoint(pos):
                states = [clean_maze(states[-1])]
                try:
                    states = A_star(states[-1])
                except:
                    print("cant reproduce without end and start")
            elif btn_play_dijk.collidepoint(pos):
                states = [clean_maze(states[-1])]
                try:
                    start = time.time()
                    states = dijka(states[-1])
                    end = time.time()
                    print(f"started after {end - start} seconds")
                except:
                    print("cant reproduce without end and start")
            elif btn_play_worst.collidepoint(pos):
                states = [clean_maze(states[-1])]

                try:
                    start = time.time()
                    states = longest_path(states[-1])
                    end = time.time()
                    print(f"started after {end - start} seconds")
                except:
                    print("cant reproduce without end and start")
            elif btn_clear.collidepoint(pos):
                states = [complete_clean_maze(states[0])]

            for i in range(3):
                if buttons_storage[i].collidepoint(pos):
                    size = avaiable_sizes[i]
                    
                    states = [create_maze_v2(size)]
                    states[0][1][size//2] = 3
                    states[0][-2][size//2] = 2

    # draw the background
    screen.fill((120, 0, 0))

    # draw the board
    pygame.draw.rect(screen, BLUE_COLOR, board)

    # draw the lines
    for i in range(size + 1):

        # portrait lines
        portrait_line = pygame.Rect(
            WIDTH * 0.02 + box_size * i, HEIGHT * 0.02, 2, BOARD_SIZE
        )
        pygame.draw.rect(screen, (180, 180, 180), portrait_line)

        # landscape lines
        landscape_line = pygame.Rect(
            WIDTH * 0.02, HEIGHT * 0.02 + box_size * i, BOARD_SIZE, 2
        )
        pygame.draw.rect(screen, (180, 180, 180), landscape_line)

    current_state = states[0]
    for i in range(size):
        for j in range(size):
            if current_state[i][j] == 1:
                # green square
                green_square = pygame.Rect(
                    WIDTH * 0.02 + box_size * j,
                    HEIGHT * 0.02 + box_size * i,
                    box_size,
                    box_size,
                )
                pygame.draw.rect(screen, WALL_COLOR, green_square)
            elif current_state[i][j] == 2:
                # blue square
                green_square = pygame.Rect(
                    WIDTH * 0.02 + box_size * j,
                    HEIGHT * 0.02 + box_size * i,
                    box_size,
                    box_size,
                )
                pygame.draw.rect(screen, (0, 0, 255), green_square)
            elif current_state[i][j] == 3:
                # blue square
                green_square = pygame.Rect(
                    WIDTH * 0.02 + box_size * j,
                    HEIGHT * 0.02 + box_size * i,
                    box_size,
                    box_size,
                )
                pygame.draw.rect(screen, (255, 0, 0), green_square)
            elif current_state[i][j] == 4:
                # blue square
                green_square = pygame.Rect(
                    WIDTH * 0.02 + box_size * j,
                    HEIGHT * 0.02 + box_size * i,
                    box_size,
                    box_size,
                )
                pygame.draw.rect(screen, (255, 255, 0), green_square)
    # draw the btn
    pygame.draw.rect(screen, WALL_COLOR, btn_wall)
    pygame.draw.rect(screen, WALL_COLOR, btn_wall, 3)
    pygame.draw.rect(screen, START_COLOR, btn_start)
    pygame.draw.rect(screen, START_COLOR, btn_start, 3)
    pygame.draw.rect(screen, END_COLOR, btn_end)
    pygame.draw.rect(screen, END_COLOR, btn_end, 3)
    pygame.draw.rect(screen, BLUE_BTN_COLOR, btn_play)
    pygame.draw.rect(screen, BLUE_BTN_COLOR, btn_play_DFS)
    pygame.draw.rect(screen, BLUE_BTN_COLOR, btn_play_A)
    pygame.draw.rect(screen, CLEAR_COLOR, btn_clear)
    pygame.draw.rect(screen, CLEAR_COLOR, btn_clear, 3)
    pygame.draw.rect(screen, BLUE_BTN_COLOR, btn_play_dijk)
    pygame.draw.rect(screen, BLUE_BTN_COLOR, btn_play_worst)

    for i in range(3):
        pygame.draw.rect(screen, BLUE_BTN_COLOR, buttons_storage[i])
        screen.blit(buttons_text[i][0], buttons_text[i][1])

    screen.blit(BFS_tex, text_BFS)
    screen.blit(DFS_tex, text_DFS)
    screen.blit(end_tex, text_end)
    screen.blit(start_tex, text_start)
    screen.blit(wall_tex, text_wall)
    screen.blit(clear_tex, text_clear)
    screen.blit(A_tex, text_A)
    screen.blit(dijk_tex, text_dijk)
    screen.blit(worst_tex, text_worst)
    if len(states) > 1:
        states.pop(0)
    clock.tick(60)
    pygame.display.update()
