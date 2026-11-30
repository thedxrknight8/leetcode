class Solution:
    def highestPeak(self, isWater: list[list[int]]) -> list[list[int]]:
        height = [[0 for _ in range(len(isWater[0]))] for _ in range(len(isWater))]

        # we can bfs from the points where there is water
        # and then append nearby elements with the height attached
        # and we should take the minimum whenever we come across another element

        q = deque()
        visited = set()

        for i in range(len(isWater)):
            for j in range(len(isWater[0])):
                if isWater[i][j] == 1:
                    q.append((i, j, 0))
                    visited.add((i, j))
            
        directions = [(-1,0),(0,-1),(1,0),(0,1)]
        while q:
            r, c, dist = q.popleft()
            print(r, c)
            height[r][c] = dist

            for dx, dy in directions:
                row = dx + r
                col = dy + c

                if 0 <= row < len(isWater) and 0 <= col < len(isWater[0]) and (row, col) not in visited:
                    q.append((row, col, dist + 1))
                    visited.add((row, col))
        
        return height

            