def hanoi(n, source='A', target='C', spare='B'):
    moves=[]
    def move(k,a,b,c):
        if k:
            move(k-1,a,c,b); moves.append((a,b)); move(k-1,c,b,a)
    move(n,source,target,spare)
    return moves

if __name__ == '__main__':
    for a,b in hanoi(int(input('Число дисков: '))): print(a,'->',b)
