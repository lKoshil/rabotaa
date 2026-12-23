def diagonal(matrix, diag=True):
    n = len(matrix)
    return [matrix[i][i if diag else n-1-i] for i in range(n)]
