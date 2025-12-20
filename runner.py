import pygame
import os

from maze import get_current, get_winning_position, algorithm, BFS
HEIGHT = 750
WIDTH = 1200
running = True


os.environ['SDL_VIDEO_WINDOW_POS'] = "100,100"
pygame.init()

BOARD_SIZE = HEIGHT * .96
BOX_SIZE = 60
#screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maze")

# state
states = [[[0 for x in range(12)] for _ in range(12)]]
states[0][10][6] = 2
states[0][0][6] = 3

goal = (0, 6)

#real board
board = pygame.Rect(WIDTH * .02, HEIGHT * .02, BOARD_SIZE, BOARD_SIZE)
clock = pygame.time.Clock()

# values
end = False
wall = False
start = False

# wall btn
btn_wall = pygame.Rect(BOARD_SIZE + 50, 100, 50, 50)

# start btn
btn_start = pygame.Rect(BOARD_SIZE + 50, 200, 50, 50)

# end btn
btn_end = pygame.Rect(BOARD_SIZE + 50, 300, 50, 50)

# play btn
btn_play = pygame.Rect(BOARD_SIZE + 50, 400, 50, 50)
while running:
    
    
    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            
            pos = event.pos
            x, y = pos
            
            if WIDTH * 0.02 < x < WIDTH * 0.02 + BOARD_SIZE and HEIGHT * 0.02 < y < HEIGHT * 0.02 + BOARD_SIZE :
                c_y = int((x - WIDTH * 0.02) // 60)
                c_x = int((y - HEIGHT * 0.02) // 60)
                if wall :
                    states[0][c_x][c_y] = 1
                elif start:
                    if get_current is not None:
                        d,f = get_current(states[0])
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
                states = algorithm(states[0])
            
            
    
    # draw the background
    screen.fill((110,0,0))
    
    # draw the board
    pygame.draw.rect(screen, (30,30,60), board)
    
    # draw the lines
    for i in range(13):
        
        # portrait lines
        portrait_line = pygame.Rect(WIDTH * 0.02 + BOX_SIZE * i , HEIGHT * 0.02, 2, BOARD_SIZE)
        pygame.draw.rect(screen, (180, 180, 180), portrait_line)
        
        # landscape lines
        landscape_line = pygame.Rect(WIDTH * 0.02 , HEIGHT * 0.02 + BOX_SIZE * i, BOARD_SIZE, 2)
        pygame.draw.rect(screen, (180, 180, 180), landscape_line)
    
    current_state = states[0]
    for i in range(12):
        for j in range(12):
            if current_state[i][j] == 1:
                # blue square
                green_square = pygame.Rect(WIDTH * 0.02 + BOX_SIZE * j, HEIGHT * 0.02 + BOX_SIZE * i, BOX_SIZE, BOX_SIZE)
                pygame.draw.rect(screen, (0, 255, 0), green_square)
            if current_state[i][j] == 2:
                # blue square
                green_square = pygame.Rect(WIDTH * 0.02 + BOX_SIZE * j, HEIGHT * 0.02 + BOX_SIZE * i, BOX_SIZE, BOX_SIZE)
                pygame.draw.rect(screen, (0, 0, 255), green_square)
            if current_state[i][j] == 3:
                # blue square
                green_square = pygame.Rect(WIDTH * 0.02 + BOX_SIZE * j, HEIGHT * 0.02 + BOX_SIZE * i, BOX_SIZE, BOX_SIZE)
                pygame.draw.rect(screen, (255, 0, 0), green_square)
            if current_state[i][j] == 4:
                # blue square
                green_square = pygame.Rect(WIDTH * 0.02 + BOX_SIZE * j, HEIGHT * 0.02 + BOX_SIZE * i, BOX_SIZE, BOX_SIZE)
                pygame.draw.rect(screen, (255, 255, 255), green_square)
    # draw the btn
    pygame.draw.rect(screen, (0, 255,0), btn_wall)
    pygame.draw.rect(screen, (0, 0,255), btn_start)
    pygame.draw.rect(screen, (255, 255,0), btn_end)
    pygame.draw.rect(screen, (255, 255,255), btn_play)
    if len(states) > 1:
        states.pop(0)
    clock.tick(60)
    pygame.display.update()

