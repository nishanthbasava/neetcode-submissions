class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # 2D-DP Problem
        # state, define dp[i][j].
        '''
        How many unique ways to get from (0,0) to this point        
        '''

        dp = [[1] * n for _ in range(m)]
        for i in range(1,m):
            for j in range(1,n):
                dp[i][j] = dp[i-1][j] + dp[i][j-1]
            
        return dp[m-1][n-1]
            