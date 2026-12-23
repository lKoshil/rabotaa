import statistics

def parse_rows(path):
    result=[]
    with open(path, encoding='utf-8') as f:
        for line in f:
            fields=line.replace(',', ' ').split()
            if len(fields)>1: result.append([int(x) for x in fields[1:]])
    return result

if __name__ == '__main__':
    rows=parse_rows(input('Путь к файлу: ')); print('Количество строк:',len(rows))
    n=int(input('Введите номер строки: '))
    if not 1 <= n <= len(rows): raise ValueError('Нет такой строки')
    print('Медианное значение в этой строке:',statistics.median(rows[n-1]))
