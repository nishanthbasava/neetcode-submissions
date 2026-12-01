class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        # Nested for loop
        # Mark spots as "visited" if in DFS/BFS, or just flip to 0
        # Keep a counter for the number of islands

        
        def dfs(r:int, c:int):
            grid[r][c] = "0"
            for dr, dc in [(0, 1), (1,0), (-1, 0), (0,-1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] == "1" :
                    dfs(nr, nc)

        count = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):

                if grid[i][j] == "0":
                    continue

                dfs(i, j)
                count += 1
            
        return count