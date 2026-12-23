def findTarget(line, targetValue):
    return line.count(targetValue)

if __name__ == '__main__': print(findTarget(input('Строка: '), input('Искомая подстрока: ')))
