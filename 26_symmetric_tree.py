def is_symmetric_tree(level):
    if not level: return True
    def mirror(i,j):
        if i>=len(level) or j>=len(level): return i>=len(level) and j>=len(level)
        if level[i] != level[j]: return False
        return mirror(2*i+1,2*j+2) and mirror(2*i+2,2*j+1)
    return mirror(1,2)
