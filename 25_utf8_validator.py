def valid_utf8(values):
    remaining=0
    for value in values:
        if not 0 <= value <= 255: return False
        if remaining:
            if value >> 6 != 0b10: return False
            remaining-=1
        elif value >> 7 == 0: continue
        elif value >> 5 == 0b110: remaining=1
        elif value >> 4 == 0b1110: remaining=2
        elif value >> 3 == 0b11110: remaining=3
        else: return False
    return remaining == 0

if __name__ == '__main__':
    import sys
    with open(sys.argv[1], encoding='utf-8') as f:
        for line in f: print(valid_utf8(list(map(int,line.split()))))
