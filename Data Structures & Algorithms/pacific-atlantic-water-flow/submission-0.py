class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        DRS = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        def check(i, j, visited, previous):
            if i < 0 or j < 0 or i >= ROWS or j >= COLS:
                return
            if (i,j) in visited:
                return
            value = heights[i][j]
            if value < previous:
                return
            visited.add((i, j))
            # print(i, j, visited, previous)
            for di, dj in DRS:
                check(i + di, j + dj, visited, value)
        
        # Pacific 
        visited_pac = set()
        for j in range(COLS):
            i = 0
            check(i, j, visited_pac, -float("inf"))
        for i in range(ROWS):
            j = 0
            check(i, j, visited_pac, -float("inf"))
        # print("visited_pac", visited_pac)
        
        # Atlantic
        visited_atl = set()
        for j in range(COLS):
            i = ROWS - 1
            check(i, j, visited_atl, -float("inf"))
        for i in range(ROWS):
            j = COLS - 1
            check(i, j, visited_atl, -float("inf"))
        # print("visited_atl", visited_atl)

        
        return list(visited_atl & visited_pac)