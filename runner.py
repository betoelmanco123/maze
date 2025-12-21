import pygame
import os

from maze import get_current, get_winning_position, algorithm, BFS, clean_maze

HEIGHT = 750
WIDTH = 1200
running = True


os.environ["SDL_VIDEO_WINDOW_POS"] = "100,100"
pygame.init()

BOARD_SIZE = HEIGHT * 0.96
# screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maze")

# state
states = [[[0 for x in range(12)] for _ in range(12)]]
states[0][10][6] = 2
states[0][0][6] = 3

# state sizes
size_1 = [[0 for x in range(4)] for _ in range(4)]
size_2 = [[0 for x in range(6)] for _ in range(6)]
size_3 = [[0 for x in range(8)] for _ in range(8)]
size_4 = [[0 for x in range(12)] for _ in range(12)]
size_5 = [[0 for x in range(16)] for _ in range(16)]
size_6 = [[0 for x in range(24)] for _ in range(24)]





goal = (0, 6)

# real board
board = pygame.Rect(WIDTH * 0.02, HEIGHT * 0.02, BOARD_SIZE, BOARD_SIZE)
clock = pygame.time.Clock()

# values
end = False
wall = False
start = False

# wall btn
btn_wall = pygame.Rect(BOARD_SIZE + 50, 100, 100, 50)

# start btn
btn_start = pygame.Rect(BOARD_SIZE + 50, 200, 100, 50)

# end btn
btn_end = pygame.Rect(BOARD_SIZE + 50, 300, 100, 50)

# play btn
btn_play = pygame.Rect(BOARD_SIZE + 50, 400, 100, 50)

# clear btn
btn_clear = pygame.Rect(BOARD_SIZE + 200, 100, 100, 50)
# btn_clear = pygame.Rect(BOARD_SIZE + 100, 500, 300, 200)

# size buttons

btn_size_1 =  pygame.Rect(BOARD_SIZE + 100, 500, 100, 50)
btn_size_2 =  pygame.Rect(BOARD_SIZE + 200, 500, 100, 50)
btn_size_3 =  pygame.Rect(BOARD_SIZE + 300, 500, 100, 50)
btn_size_4 =  pygame.Rect(BOARD_SIZE + 100, 550, 100, 50)
btn_size_5 =  pygame.Rect(BOARD_SIZE + 200, 550, 100, 50)
btn_size_6 =  pygame.Rect(BOARD_SIZE + 300, 550, 100, 50)
size = 12
box_size = 5 * size
while running:
    box_size = BOARD_SIZE // size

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

            if btn_wall.collidepoint(pos):
                start = False
                end = False
                wall = True
            if btn_start.collidepoint(pos):
                end = False
                start = True
                wall = False
            if btn_end.collidepoint(pos):
                end = True
                start = False
                wall = False
            if btn_play.collidepoint(pos):
                states = [clean_maze(states[0])]
                states = BFS(states[0])
            if btn_clear.collidepoint(pos):
                states = [clean_maze(states[0])]
            if btn_size_1.collidepoint(pos):
                size = 4
                states = [[[0 for x in range(size)] for _ in range(size)]]
            if btn_size_2.collidepoint(pos):
                size = 6
                states = [[[0 for x in range(size)] for _ in range(size)]]
            if btn_size_3.collidepoint(pos):
                size = 8
                states = [[[0 for x in range(size)] for _ in range(size)]]
            if btn_size_4.collidepoint(pos):
                size = 12
                states = [[[0 for x in range(size)] for _ in range(size)]]
            if btn_size_5.collidepoint(pos):
                size = 16
                states = [[[0 for x in range(size)] for _ in range(size)]]
            if btn_size_6.collidepoint(pos):
                size = 24
                states = [[[0 for x in range(size)] for _ in range(size)]]

    # draw the background
    screen.fill((110, 0, 0))

    # draw the board
    pygame.draw.rect(screen, (30, 30, 60), board)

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
                # blue square
                green_square = pygame.Rect(
                    WIDTH * 0.02 + box_size * j,
                    HEIGHT * 0.02 + box_size * i,
                    box_size,
                    box_size,
                )
                pygame.draw.rect(screen, (0, 255, 0), green_square)
            if current_state[i][j] == 2:
                # blue square
                green_square = pygame.Rect(
                    WIDTH * 0.02 + box_size * j,
                    HEIGHT * 0.02 + box_size * i,
                    box_size,
                    box_size,
                )
                pygame.draw.rect(screen, (0, 0, 255), green_square)
            if current_state[i][j] == 3:
                # blue square
                green_square = pygame.Rect(
                    WIDTH * 0.02 + box_size * j,
                    HEIGHT * 0.02 + box_size * i,
                    box_size,
                    box_size,
                )
                pygame.draw.rect(screen, (255, 0, 0), green_square)
            if current_state[i][j] == 4:
                # blue square
                green_square = pygame.Rect(
                    WIDTH * 0.02 + box_size * j,
                    HEIGHT * 0.02 + box_size * i,
                    box_size,
                    box_size,
                )
                pygame.draw.rect(screen, (255, 255, 255), green_square)
    # draw the btn
    pygame.draw.rect(screen, (0, 255, 0), btn_wall)
    pygame.draw.rect(screen, (0, 0, 255), btn_start)
    pygame.draw.rect(screen, (255, 0, 0), btn_end)
    pygame.draw.rect(screen, (255, 255, 255), btn_play)
    pygame.draw.rect(screen, (0, 0, 0), btn_clear)
    pygame.draw.rect(screen, (100, 0, 0), btn_size_1)
    pygame.draw.rect(screen, (0, 100, 0), btn_size_2)
    pygame.draw.rect(screen, (0, 0, 100), btn_size_3)
    pygame.draw.rect(screen, (100, 0, 0), btn_size_6)
    pygame.draw.rect(screen, (0, 100, 0), btn_size_5)
    pygame.draw.rect(screen, (0, 0, 100), btn_size_4)
    if len(states) > 1:
        states.pop(0)
    clock.tick(60)
    pygame.display.update()
