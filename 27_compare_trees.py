def identical_trees(a,b):
    return a == b

def differing_nodes(a,b):
    n=max(len(a),len(b)); return [(i, a[i] if i<len(a) else None, b[i] if i<len(b) else None) for i in range(n) if (a[i] if i<len(a) else None)!=(b[i] if i<len(b) else None)]
