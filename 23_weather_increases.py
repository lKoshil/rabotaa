from datetime import date

def increasing_days_by_month(path):
    temps={}
    with open(path, encoding='utf-8') as f:
        for line in f:
            parts=line.split()
            if len(parts)>=3:
                _, day, temp=parts[:3]
                temps[date.fromisoformat(day)] = float(temp)
    counts=[0]*12
    by_month={}
    for d,t in sorted(temps.items()): by_month.setdefault((d.year,d.month),[]).append(t)
    for (_,month), values in by_month.items():
        counts[month-1] += sum(b>a for a,b in zip(values, values[1:]))
    return counts

if __name__ == '__main__':
    import sys
    names='Январь Февраль Март Апрель Май Июнь Июль Август Сентябрь Октябрь Ноябрь Декабрь'.split()
    print('\n'.join(f'{name}: {count}' for name,count in zip(names,increasing_days_by_month(sys.argv[1]))))
