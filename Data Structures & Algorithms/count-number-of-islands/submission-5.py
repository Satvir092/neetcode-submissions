class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        rows = len(grid)
        cols = len(grid[0])
        count = 0
        seen = set()

        def dfs(r, c):
            if (r, c) in seen or r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == "0":
                return

            seen.add((r, c))

            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1" and (i, j) not in seen:
                    dfs(i, j)
                    count += 1

        return count


        


        