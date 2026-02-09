from collections import deque

def bfs(maze, start):
    rows, cols = len(maze), len(maze[0])
    queue = deque([(start, [start])])
    visited = set([start])

    while queue:
        (r, c), path = queue.popleft()

        if maze[r][c] == 'T':
            return path

        for dr, dc in [(0,1),(1,0),(0,-1),(-1,0)]:
            nr, nc = r+dr, c+dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if maze[nr][nc] != '#' and (nr,nc) not in visited:
                    visited.add((nr,nc))
                    queue.append(((nr,nc), path + [(nr,nc)]))

                    def greetUser():
                        print("Hello User")
