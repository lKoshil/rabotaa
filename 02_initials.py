def initials(full_name):
    parts = full_name.split()
    if len(parts) != 3: raise ValueError('Введите фамилию, имя и отчество')
    return '.'.join(part[0].upper() for part in parts) + '.'

if __name__ == '__main__': print(initials(input()))
