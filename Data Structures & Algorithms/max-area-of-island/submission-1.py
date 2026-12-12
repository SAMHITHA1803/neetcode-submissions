class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows=len(grid)
        cols=len(grid[0])
        dir=[(0,1),(0,-1),(1,0),(-1,0)]
        islands=0
        maxi=0
        def dfs(r,c):
            if r<0 or c<0 or r>=rows or c>=cols or grid[r][c]==0:
                return 0
            grid[r][c]=0
            area=1
            for x,y in dir:
                area+=dfs(r+x,c+y)
            return area
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1:
                    area=dfs(r,c)
                    maxi=max(maxi,area)
        return maxi 