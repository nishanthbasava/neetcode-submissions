class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # 2D-DP Problem
        # state, define dp[i][j].
        '''
        How many unique ways to get from (0,0) to this point        
        '''

        row = [1] * n

        for i in range(1, m):
            for j in range(1, n):
                row[j] = row[j] + row[j-1]

        return row[n-1]