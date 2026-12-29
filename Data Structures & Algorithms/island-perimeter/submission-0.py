class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        def neighbours(i,j):
            count = 0
            if (i+1 in range(len(grid))) and (grid[i+1][j] == 1):
                count +=1
            if (i-1 in range(len(grid))) and (grid[i-1][j] == 1):
                count +=1
            if (j+1 in range(len(grid[i]))) and (grid[i][j+1] == 1):
                count +=1
            if (j-1 in range(len(grid[i]))) and (grid[i][j-1] == 1):
                count +=1
            return count

        result = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 1:
                    if neighbours(i,j) == 0:
                        result +=4
                    elif neighbours(i,j) == 1:
                        result += 3
                    elif neighbours(i,j) == 2:
                        result +=2
                    elif neighbours(i,j) == 3:
                        result +=1
        return result
                



            