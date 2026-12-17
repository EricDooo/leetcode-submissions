from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        n, m = len(grid), len(grid[0])
        q = deque([(r,c) for r in range(n) for c in range(m) if grid[r][c] == 0])
        seen = set(q)
        directions = [[0,1],[0,-1],[1,0],[-1,0]]
        def addCell(r,c):
            if 0<=r<n and 0<=c<m and (r,c) not in seen and grid[r][c] != -1:
                seen.add((r,c))
                q.append((r,c))
            return
        depth = 0
        while q:
            for _ in range(len(q)):
                r,c = q.popleft()
                grid[r][c] = depth
                for dr, dc in directions:
                    addCell(r+dr, c+dc)
            depth += 1
        
