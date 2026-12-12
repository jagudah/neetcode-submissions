class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [[1,0], [0,1], [-1, 0], [0,-1]]
        self.res = 0

        def bfs(r, c):
            q = deque()
            q.append((r, c))
            grid[r][c] = 0
            temp = 1
            while q:
                qr, qc = q.popleft()
                for dr, dc in directions:
                    nr, nc = qr + dr, qc + dc
                    if nr not in range(ROWS) or nc not in range(COLS) or grid[nr][nc] != 1:
                        continue
                    q.append((nr, nc))
                    grid[nr][nc] = 0
                    temp += 1
            self.res = max(self.res, temp)
        
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    bfs(i, j)
        return self.res