def is_symmetric(n, matrix):
    return all(matrix[i][j] == matrix[j][i] for i in range(n) for j in range(i+1,n))
