import random
maze = [
    [2, 0, 0],
    [0, 1, 1],
    [0, 0, 3],
]


def print_maze(maze):
    for i in maze:
        for k in i:
            print(k, end=" ")
        print()



def get_winning_position(maze):

    for row in range(len(maze)):
        for column in range(len(maze[0])):
            if maze[row][column] == 3:
                return (row, column)


def get_current(maze):
    for row in range(len(maze)):
        for column in range(len(maze[0])):
            if maze[row][column] == 2:
                return (row, column)
    return None

def get_neighbors(maze, position) -> set:
    x_size = len(maze[0])
    y_size = len(maze)
    neighbors = list()
    row, column = position

    for dy in range(-1, 2):
        for dx in range(-1, 2):
            if dx == dy:
                continue
            if dx == 0 and dy == 0:
                continue

            if dx != 0 and dy != 0:
                continue
            ny = row + dy
            nx = column + dx

            if nx >= 0 and nx < x_size and ny >= 0 and ny < y_size:
                if not maze[ny][nx] == 1:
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
                if not maze[ny][nx] == 1:
                    diff = abs(ny - y_goal) + abs(nx - x_goal)
                    neighbors[(ny, nx)] = diff
    sorted_elements = dict(sorted(neighbors.items(), key=lambda x: x[1]))
    return list(sorted_elements.keys())


def algorithm(maze):

    states = list()

    def backtracking(
        maze, goal=None, current=None, visited=None, states=None, parent=None
    ):
        if states is None:
            states = []
        if visited is None:
            visited = [get_current(maze)]
        if goal is None:
            goal = get_winning_position(maze)
        if current is None:
            current = get_current(maze)
        y, x = current

        if parent is None:
            node = Node(parent=None, position=current)
        else:
            node = Node(parent=parent, position=current)
        if current == goal:
            print(node)
            path = node.get_record()
            print(f"Path found: {path}")
            return path

        neighbors = get_neighbors(maze, current)

        for neighbor in neighbors:
            if neighbor in visited:
                continue
            ny, nx = neighbor
            maze[y][x] = 0
            maze[ny][nx] = 2
            visited.append(neighbor)
            states.append([[x for x in row] for row in maze])
            result = backtracking(
                maze, goal, neighbor, visited, states=states, parent=node
            )
            if result is not None:
                maze[ny][nx] = 0
                return result
        maze[y][x] = 2
        return None

    path = backtracking(maze, states=states)
    for i in path:
        x, y = i
        current = [[x for x in row] for row in states[-1]]
        current[x][y] = 4
        states.append(current)
    return states


def BFS(maze):

    # get the info
    maze = [[x for x in row] for row in maze]
    goal = get_winning_position(maze)
    current_position = get_current(maze)
    bx, by = current_position
    frontier = [(current_position, None)]
    father = None
    visited = {current_position}
    states = []

    while frontier:
        current_position, father = frontier.pop(0)

        node = Node(parent=father, position=current_position)
        values = get_neighbors(maze, current_position)
        for i in values:
            if i not in visited:
                visited.add(i)
                frontier.append((i, node))
        states.append([[x for x in row] for row in maze])


        if current_position == goal:
            path = node.get_record()
            states[-1][t][r] = 0
            states[-1][bx][by] = 2
            break
        t, r = current_position
        x, y = get_current(maze)
        maze[x][y] = 0
        maze[t][r] = 2
    for k in path[1:-1]:
        x, y = k
        temp = [[x for x in row] for row in states[-1]]
        temp[x][y] = 4
        states.append(temp)
    return states

def DFS(maze):

    # get the info
    maze = [[x for x in row] for row in maze]
    goal = get_winning_position(maze)
    current_position = get_current(maze)
    bx, by = current_position
    frontier = [(current_position, None)]
    father = None
    visited = {current_position}
    states = []

    while frontier:
        current_position, father = frontier.pop(-1)

        node = Node(parent=father, position=current_position)
        values = get_neighbors(maze, current_position)
        for i in values:
            if i not in visited:
                visited.add(i)
                frontier.append((i, node))
        states.append([[x for x in row] for row in maze])


        if current_position == goal:
            path = node.get_record()
            states[-1][t][r] = 0
            states[-1][bx][by] = 2
            break
        t, r = current_position
        x, y = get_current(maze)
        maze[x][y] = 0
        maze[t][r] = 2
    for k in path[1:-1]:
        x, y = k
        temp = [[x for x in row] for row in states[-1]]
        temp[x][y] = 4
        states.append(temp)
    return states

def walkable(maze):
    count = 0
    for i in maze:
        for k in i:
            if i == 0:
                count += 1
    return count

def longest_path(maze):
    paths = list()

    # get the info
    maze = [[x for x in row] for row in maze]
    goal = get_winning_position(maze)
    current_position = get_current(maze)
    frontier = [(current_position, None)]
    father = None
    visited = {current_position}
    states = [maze]

    while frontier:
        current_position, father = frontier.pop(-1)

        node = Node(parent=father, position=current_position)
        values = get_neighbors(maze, current_position)
        for i in values:
            if i not in visited:
                visited = set(node.get_record())
                frontier.append((i, node))
        if current_position == goal:
            paths.append(node)

    limit = -10
    selected = None
    for i in paths:
        if i.get_size() > limit:
            limit = i.get_size()
            selected = i
    path = selected.get_record()
    for k in path[1:-1]:
        x, y = k
        temp = [[x for x in row] for row in states[-1]]
        temp[x][y] = 4
        states.append(temp)
    return states

def A_star(maze):

    # get the info
    maze = [[x for x in row] for row in maze]
    goal = get_winning_position(maze)
    current_position = get_current(maze)
    bx, by = current_position
    frontier = [(current_position, None)]
    father = None
    visited = {current_position}
    states = []

    while frontier:
        choosen = get_less_cost_a_star(frontier, goal)
        frontier.remove(choosen)
        current_position, father = choosen

        node = Node(parent=father, position=current_position)
        values = get_neighbors(maze, current_position)
        for i in values:
            if i not in visited:
                visited.add(i)
                frontier.append((i, node))
        states.append([[x for x in row] for row in maze])


        if current_position == goal:
            path = node.get_record()
            states[-1][t][r] = 0
            states[-1][bx][by] = 2
            break
        t, r = current_position
        x, y = get_current(maze)
        maze[x][y] = 0
        maze[t][r] = 2
    for k in path[1:-1]:
        x, y = k
        temp = [[x for x in row] for row in states[-1]]
        temp[x][y] = 4
        states.append(temp)
    return states


def dijka(maze):

    # get the info
    maze = [[x for x in row] for row in maze]
    goal = get_winning_position(maze)
    current_position = get_current(maze)
    bx, by = current_position
    frontier = [(current_position, None)]
    father = None
    visited = {current_position}
    states = []

    while frontier:
        choosen = get_less_cost_dijk(frontier)
        frontier.remove(choosen)
        current_position, father = choosen

        node = Node(parent=father, position=current_position)
        values = get_neighbors(maze, current_position)
        for i in values:
            if i not in visited:
                visited.add(i)
                frontier.append((i, node))
        states.append([[x for x in row] for row in maze])


        if current_position == goal:
            path = node.get_record()
            states[-1][t][r] = 0
            states[-1][bx][by] = 2
            break
        t, r = current_position
        x, y = get_current(maze)
        maze[x][y] = 0
        maze[t][r] = 2
    for k in path[1:-1]:
        x, y = k
        temp = [[x for x in row] for row in states[-1]]
        temp[x][y] = 4
        states.append(temp)
    return states

def get_less_cost_a_star(node_list, goal):
    value = 1000
    selected = None
    x_goal, y_goal = goal
    for i in node_list:
        position, father = i
        nx, ny = position
        if father is None:
            result = 0
        else:
            diff = abs(ny - y_goal) + abs(nx - x_goal)
            result = len(father.get_record()) + diff
        if result < value:
            value = result
            selected = i
    return selected
             
def get_less_cost_dijk(node_list):
    value = 1000
    selected = None
    for i in node_list:
        position, father = i
        nx, ny = position
        if father is None:
            result = 0
        else:
            result = len(father.get_record()) 
        if result < value:
            value = result
            selected = i
    return selected
        

class Node:
    def __init__(self, parent, position):
        self.parent = parent
        self.position = position
        self.record = list([position])

    def __str__(self):
        if self.parent is not None:
            print(f"my parent is {self.parent.position}")
        else:
            print("I'm the root node")
        return ""

    def get_record(self):
        if self.parent is None:
            return [self.position]
        return self.parent.get_record() + [self.position]
    def get_size(self):
        return len(self.get_record())
    
    
def count_neigboors(position, maze):
    counter = 0
    row, column = position
    length = len(maze)
    for dy in range(-1, 2):
        for dx in range(-1, 2):

            if dx == 0 and dy == 0:
                continue
            ny = row + dy
            nx = column + dx


            if ny < 0 or ny >= length or nx < 0 or nx >= length:
                counter += 1
            elif maze[ny][nx] == 1:
                counter += 1
    return counter
    
def step(maze):
    new = [[x for x in row] for row in maze]
    
    for i in range(1, len(maze) - 1):
        for j in range(1, len(maze[0]) - 1):
            if count_neigboors((i, j), maze) >= 5:
                new[i][j] = 1
            else:
                new[i][j] = 0
    return new

def create_maze(maze):
    """
    Docstring for create_maze
    
    :param maze: this maze must be empty and will determinate the 
    len of the maze result
    """
    length = len(maze)
    for i in range(length):
        for j in range(length):
            if random.random() <= .45 :
                maze[i][j] = 1
            else:
                maze[i][j] = 0
    print_maze(maze)
    for i in range(1):
        maze = step(maze)
    return maze



def clean_maze(maze):
    maze = [[x if x != 4   else 0 for x in row]for row in maze]
    return maze
def complete_clean_maze(maze):
    maze = [[0 if x == 1 or x == 4  else x for x in row]for row in maze]
    return maze



def free_neighbors(x, y, maze):
    count = 0
    for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
        if maze[x+dx][y+dy] == 0:
            count += 1
    return count

def is_culdesac(x, y, maze):
    return maze[x][y] == 0 and free_neighbors(x, y, maze) == 1



def break_all_culdesacs_once(maze):
    rows, cols = len(maze), len(maze[0])
    to_break = []

    for x in range(1, rows-1):
        for y in range(1, cols-1):
            if is_culdesac(x, y, maze):
                for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                    wx, wy = x+dx, y+dy
                    cx, cy = x+2*dx, y+2*dy
                    if maze[wx][wy] == 1 and maze[cx][cy] == 0:
                        to_break.append((wx, wy))
                        break

    for x, y in to_break:
        maze[x][y] = 0

    return len(to_break) > 0

                    
def create_maze_v2(length) -> list:
    length += 2
    maze = [[1 for _ in range(length)] for row in range(length)]
    option = (
    random.randrange(1, length, 2),
    random.randrange(1, length, 2)
    )
    maze[option[0]][option[1]] = 0

    create_back(option, maze)

    while break_all_culdesacs_once(maze):
        pass

    maze_1 = [row[1:-1] for row in maze[1:-1]]
    return maze_1

    

def create_back(position, maze):
    length = len(maze)
    x, y = position
    directions = [(2, 0), (-2, 0), (0, -2), (0, 2)]
    random.shuffle(directions)
    for dx, dy in directions:
        nx, ny = dx + x, dy + y
        if 0 <= nx < length and 0 <= ny < length and maze[nx][ny] == 1:
            maze[x + dx // 2][y + dy // 2] = 0
            maze[nx][ny] = 0

            create_back((nx, ny), maze)
def main():
    create_maze_v2(4)
    # value = BFS(maze)

if __name__ == "__main__":
    main()
