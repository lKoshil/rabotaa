def find_in_matrix(matrix, target):
    found = [(i,j) for i,row in enumerate(matrix) for j,value in enumerate(row) if value == target]
    return len(found), found
