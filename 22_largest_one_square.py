def largest_square(matrix):
    if not matrix or not matrix[0]: return 0, []
    rows, cols = len(matrix), len(matrix[0]); dp = [[0]*cols for _ in range(rows)]; best=0; end=(0,0)
    for i in range(rows):
        for j in range(cols):
            if str(matrix[i][j]) == '1':
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) if i and j else 1
                if dp[i][j] > best: best=dp[i][j]; end=(i,j)
    r,c=end
    square=[['1']*best for _ in range(best)] if best else []
    return best*best, square
