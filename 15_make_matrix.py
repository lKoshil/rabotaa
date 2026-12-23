def make_matrix(rows, cols, values):
    if len(values) != rows*cols: raise ValueError('Количество чисел должно равняться rows*cols')
    return [values[i*cols:(i+1)*cols] for i in range(rows)]

if __name__ == '__main__':
    r, c = int(input()), int(input()); values = list(map(int, input().split()))
    for row in make_matrix(r,c,values): print(*row)
