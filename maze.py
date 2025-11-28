"""
S..#
..#.
...E
"""

maze = [
    ["S", ".", ".", "#"],
    [".", "#", "#", "."],
    [".", ".", ".", "."],
    [".", ".", ".", "E"],
]

def print_maze(maze):
    for i in maze:
        for k in i:
            print(k, end=" ")
        print()
    print("---------------------")

def get_winning_position(maze):

    for row in range(len(maze)):
        for column in range(len(maze)):
            if maze[row][column] == "E":
                return (row, column)
            
def get_current(maze):
    for row in range(len(maze)):
        for column in range(len(maze)):
            if maze[row][column] == "S":
                return (row, column)

def get_neighbors(maze, position):
    x_size = len(maze[0])
    y_size = len(maze)
    neighbors = []
    row, column = position

    for dy in range(-1, 2):
        for dx in range(-1, 2):
            if dx == 0 and dy == 0:
                continue

            ny = row + dy
            nx = column + dx

            if nx >= 0 and nx < x_size and ny >= 0 and ny < y_size:
                if not maze[ny][nx] == "#":
                    neighbors.append((ny, nx))
    return neighbors


def get_best_neighbor(maze, position):
    x_size = len(maze[0])
    y_size = len(maze)
    neighbors = dict()
    row, column = position
    goal = get_winning_position(maze)
    y_goal, x_goal = goal
    for dy in range(-1, 2):
        for dx in range(-1, 2):
            if dx == 0 and dy == 0:
                continue

            ny = row + dy
            nx = column + dx

            if nx >= 0 and nx < x_size and ny >= 0 and ny < y_size:
                if not maze[ny][nx] == "#":
                    diff = abs(ny - y_goal) + abs(nx - x_goal)
                    neighbors[(ny, nx)] = diff
    sorted_elements = dict(sorted(neighbors.items(), key=lambda x: x[1]))
    return list(sorted_elements.keys())




def backtracking(maze, goal, current=None, visited=[get_current(maze)]):

    if current is None:
        current = get_current(maze)
    y, x = current
    if current == goal:
        return True

    neighbors = get_best_neighbor(maze, current)

    for neighbor in neighbors:
        if neighbor in visited:
            continue
        ny, nx = neighbor
        maze[y][x] = "."
        maze[ny][nx] = "S"
        visited.append(neighbor)
        print_maze(maze)
        if backtracking(maze, goal, neighbor, visited):
            return True
        maze[ny][nx] = "."
    maze[y][x] = "S"
    return False


backtracking(maze, get_winning_position(maze))
